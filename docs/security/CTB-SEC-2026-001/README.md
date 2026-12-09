# CTB-SEC-2026-001 — Public report and evidence

**Date:** December 9, 2026 · **Founder identity:** Nexus.Zero

- [English engineering and security verification report](SECURITY-VERIFICATION.md)
- [27 security test results](evidence/audit-results.txt)
- [12 fixed payment test results](evidence/payment-results.txt)
- [Five local integration groups](evidence/integration-results.txt)
- [140 source syntax checks](evidence/syntax-results.txt)
- [Original SHA-256 manifest](SHA256SUMS.txt)
- [Detached Ed25519 signature](REPORT-SIGNATURE.sig)
- [Report-specific public key](REPORT-PUBLIC-KEY.pem)
- [Original full-bundle verification instructions](VERIFY.md)

The original full report bundle was verified before publication. This repository contains the signed English Markdown report, four recorded logs, manifest, signature, public key and verification instructions. The PDF, source fingerprint list and audit script remain in the original offline release bundle and are not hosted in this directory. Their hashes are retained in the original manifest. The public repository is not a substitute for that full bundle.

To verify the available files after downloading this directory, use OpenSSL 3 and GNU sha256sum:

```sh
openssl pkeyutl -verify -pubin -inkey REPORT-PUBLIC-KEY.pem -rawin -in SHA256SUMS.txt -sigfile REPORT-SIGNATURE.sig
sha256sum --ignore-missing -c SHA256SUMS.txt
```

For full verification, obtain the original complete report bundle and follow VERIFY.md. Original ZIP SHA-256: `bfb30edbcb57059ffa0fbff8887c919a2399c781c53e8d617f4dce866016a9fc`.

The report-specific signature authenticates the manifest. It does not establish an independent auditor's identity or guarantee production security. No founder private key or production credential is published.
