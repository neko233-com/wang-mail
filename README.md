# wang-mail

English | [简体中文](README-CN.md)

Bounded MIME construction and explicit synthetic-loopback SMTP submission in Wang. The root supports `BuildMessage`, `SmtpSend`, `SmtpSendAuth` and `SmtpSendLocalBounded`. Use the optional [verified implicit TLS child](tls/README.md) for an independently trusted endpoint, certificate name and CA.

- Root plaintext is **numeric 127.0.0.1:port only**, fixture/trusted loopback scope. Never send real credentials over plaintext. Invalid envelope/domain or duplicates, controls, overlong subject/body and invalid credentials reject before connection; simple ASCII addr-spec only (max16 recipients, To line900 bytes, 45-byte subject, 256KiB body).
- One absolute monotonic deadline (1–60000ms), complete nonblocking window send, exact CRLF replies (512-byte line, 32 same-code lines), advertised AUTH PLAIN only; no LOGIN fallback or automatic retry. Error strings are fixed; raw peer response text is not exposed.
- `SmtpResult.UnknownOutcome` indicates incomplete DATA write or malformed/missing final response after 354. Do not replay automatically. Known accepted DATA remains success even if QUIT fails. No durable delivery or exactly-once claim.
- `TrustedSmtpWire` and `SubmitOwnedWire` are explicit caller-owned embedding seams, not trust assertions; only use reviewed transport implementations. The maintained TLS child never exposes its private raw wire.
- Canonical dependency alias `Mail`, entry `src/Lib.wang`; Git distribution and historical tags unchanged.

Actual Mac primary retirement compiler19f2689062bb CWANG=0 strict ownership clean, existing VM8/8 plus four new safety cases (real loopback deadline, no dispatch injection, malformed/capability and DATA uncertainty). Optional TLS child independent real synthetic loopback TLS1.3 VM5/5 and native2/2; no actual external mail, STARTTLS, real SMTP provider or other-platform claim.
