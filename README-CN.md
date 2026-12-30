# wang-mail

[English](README.md) | 简体中文

有界 MIME 构造与显式本地 SMTP 测试提交。根模块明文仅允许标准数字回环地址 127.0.0.1:port，禁止发送真实凭据。地址、域名、控制字符、重复收件人、长度与超时在连接前检查。完整发送、同状态码 CRLF 多行响应，AUTH PLAIN 必须由服务器声明，不回退 LOGIN、不自动重试。

DATA 354 之后缺失或损坏最终应答时返回 UnknownOutcome，不能自动重放。已确认 250 不因 QUIT 失败改变。可选 [TLS 子包](tls/README.md) 提供显式证书名和 DER CA 的隐式 TLS 验证，绝不回退明文，未实现 STARTTLS。

当前 Mac 19f2689 CWANG=0 根模块所有权检查通过，原有 VM8/8、新安全测试4/4；子模块独立本地合成 TLS1.3 测试 VM5/5、原生2/2。非真实邮件服务、投递保证或跨平台生产认证。
