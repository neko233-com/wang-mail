---
name: wang-mail
description: "Bounded MIME and explicit fixture-loopback SMTP, no real credential or replay."
---
# Wang Mail
- Exact canonical source bb3588c0fa680476071d96b023cd700a3226bf62; package wang-mail entry src/Lib.wang, alias Mail. Optional MailTls child is separate same-source git_package subdir tls; keep exact v3 lock.
- BuildMessage admits a bounded simple envelope, returns empty on invalid. Root SmtpSend/SmtpSendAuth and SmtpSendLocalBounded are exact 127.0.0.1:port plaintext only, never real credentials. AUTH PLAIN must be advertised; no automatic LOGIN fallback, no retry. SmtpResult.UnknownOutcome after DATA means reconcile explicitly, never automatically replay. TrustedSmtpWire is caller-owned trusted seam, not proof of verified encryption.
- Strict19f2689 CWANG=0 primary root ownership clean and actual VM8/8 existing +4 safety tests. Verify only affected tests in owned synthetic fixture, no live mail. Do not claim delivery, production or other-platform acceptance.
