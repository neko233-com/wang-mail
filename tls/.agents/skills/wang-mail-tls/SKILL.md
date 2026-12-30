---
name: wang-mail-tls
description: "Optional verified implicit TLS SMTP with bounded owned root engine."
---
# Wang Mail TLS
- Exact source bb3588c0fa680476071d96b023cd700a3226bf62; package wang-mail-tls entry src/Lib.wang; canonical alias MailTls and exact same-source Mail root. Use git_package subdir tls and checked v3 lock.
- SmtpSendVerified requires independent numeric IPv4 endpoint, trusted name and explicit DER CA, one absolute bounded timeout. Authenticated TLS before greeting/AUTH, no plaintext or STARTTLS fallback, advertised PLAIN only. No hidden replay, no external credential discovery. Do not expose raw wire or assert trust.
- Actual current Mac19f2689 CWANG=0 synthetic TLS1.3 peer VM5/5 and stock native empty compiler PATH2/2. See README exact ordinary consumer fixture runner, no real SMTP/mail delivery or production/platform claim.
