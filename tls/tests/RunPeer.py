#!/usr/bin/env python3
"""Independent disposable loopback TLS 1.3 SMTP peer; never delivers mail."""
import base64,os,pathlib,socket,ssl,subprocess,tempfile,threading,tomllib
compiler=os.environ["WANG_GATE_COMPILER"]
project=pathlib.Path(os.environ["WANG_GATE_PROJECT"]).resolve(strict=True)
assert project.is_dir() and (project/"wang.toml").is_file()
assert os.environ.get("CWANG")=="0"
def openssl(*args):
    subprocess.run(["openssl",*args],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=15)
def certs(d):
    for name in ("ca","wrong"):
        openssl("req","-x509","-newkey","ec","-pkeyopt","ec_paramgen_curve:P-256","-nodes","-days","1","-sha256","-subj","/CN=SMTP Fixture "+name,"-addext","basicConstraints=critical,CA:TRUE","-addext","keyUsage=critical,keyCertSign,cRLSign","-keyout",str(d/(name+".key")),"-out",str(d/(name+".pem")))
        openssl("x509","-in",str(d/(name+".pem")),"-outform","DER","-out",str(d/(name+".der")))
    openssl("req","-newkey","ec","-pkeyopt","ec_paramgen_curve:P-256","-nodes","-subj","/CN=localhost","-keyout",str(d/"peer.key"),"-out",str(d/"peer.csr"))
    (d/"peer.ext").write_text("basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth\nsubjectAltName=DNS:localhost\n")
    openssl("x509","-req","-in",str(d/"peer.csr"),"-CA",str(d/"ca.pem"),"-CAkey",str(d/"ca.key"),"-set_serial","1","-days","1","-sha256","-extfile",str(d/"peer.ext"),"-out",str(d/"peer.pem"))
def line(sock):
    out=bytearray()
    while len(out)<1024:
        b=sock.recv(1)
        assert b,"unexpected EOF"
        out+=b
        if out.endswith(b"\r\n"):return bytes(out)
    raise AssertionError("oversize command")
def peer(listener,ctx,mode,errors):
    try:
        conn,_=listener.accept()
        with conn:
            conn.settimeout(3)
            try: tls=ctx.wrap_socket(conn,server_side=True)
            except ssl.SSLError:
                assert mode in ("wrong_name","wrong_ca");return
            with tls:
                assert tls.version()=="TLSv1.3" and tls.selected_alpn_protocol() is None
                if mode in ("wrong_name","wrong_ca"):
                    assert tls.recv(1)==b"";return
                tls.sendall(b"220 fixture ESMTP\r\n")
                assert line(tls)==b"EHLO client.fixture\r\n"
                if mode=="malformed":
                    tls.sendall(b"250-fixture\r\n550 AUTH PLAIN\r\n")
                    assert tls.recv(1)==b"";return
                tls.sendall(b"250-fixture\r\n250 AUTH PLAIN\r\n")
                assert line(tls)==b"AUTH PLAIN "+base64.b64encode(b"\0fixture-user\0fixture-secret")+b"\r\n"
                tls.sendall(b"235 auth accepted\r\n")
                assert line(tls)==b"MAIL FROM:<from@fixture.test>\r\n";tls.sendall(b"250 sender\r\n")
                assert line(tls)==b"RCPT TO:<to@fixture.test>\r\n";tls.sendall(b"250 recipient\r\n")
                assert line(tls)==b"DATA\r\n";tls.sendall(b"354 go\r\n")
                body=b""
                while True:
                    ln=line(tls)
                    if ln==b".\r\n":break
                    body+=ln;assert len(body)<4096
                assert b"From: from@fixture.test\r\n" in body and b"To: to@fixture.test\r\n" in body
                assert base64.b64encode(b"synthetic body") in body
                if mode=="drop":return
                tls.sendall(b"250 accepted\r\n");assert line(tls)==b"QUIT\r\n";tls.sendall(b"221 bye\r\n")
    except BaseException as exc: errors.append(repr(exc))
with tempfile.TemporaryDirectory(prefix="wang-mail-local-tls-") as td:
    d=pathlib.Path(td);certs(d);ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.minimum_version=ssl.TLSVersion.TLSv1_3;ctx.maximum_version=ssl.TLSVersion.TLSv1_3
    ctx.load_cert_chain(str(d/"peer.pem"),str(d/"peer.key"))
    subprocess.run([compiler,"check",str(project),"--ownership"],check=True,timeout=20)
    modes=os.environ.get("WANG_GATE_MODE","ok,wrong_name,wrong_ca,malformed,drop").split(",")
    assert modes and all(m in ("ok","wrong_name","wrong_ca","malformed","drop") for m in modes)
    lane=os.environ.get("WANG_GATE_LANE","vm");assert lane in ("vm","native")
    base=[compiler,"run",str(project),"--"]; child_env=None
    if lane=="native":
        out=d/"native";home=d/"home";home.mkdir()
        clean={"CWANG":"0","PATH":"","HOME":str(home)}
        subprocess.run([compiler,"build-bin",str(project),"--no-plugins","-o",str(out)],env=clean,check=True,timeout=45)
        package=tomllib.loads((project/"wang.toml").read_text())["package"]["name"]
        base=[str(out/package)];child_env=clean
    for mode in modes:
        errors=[]
        with socket.socket() as listener:
            listener.bind(("127.0.0.1",0));listener.listen(1);listener.settimeout(4);endpoint="127.0.0.1:"+str(listener.getsockname()[1])
            t=threading.Thread(target=peer,args=(listener,ctx,mode,errors));t.start()
            ca=d/("wrong.der" if mode=="wrong_ca" else "ca.der")
            result=subprocess.run(base+[mode,endpoint,"wrong.fixture" if mode=="wrong_name" else "localhost",ca.read_bytes().hex()],env=child_env,capture_output=True,text=True,timeout=6)
            t.join(5);assert not t.is_alive() and not errors,(mode,errors,result.stdout,result.stderr)
            assert result.returncode==0 and ("PASS "+mode) in result.stdout,(mode,result.stdout,result.stderr)
            listener.settimeout(.05)
            try:ex,_=listener.accept();ex.close();raise AssertionError("unexpected replay")
            except TimeoutError:pass
        print(lane,"TLS1.3",mode,"PASS",flush=True)
