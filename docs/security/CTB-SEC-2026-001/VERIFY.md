# Verify the report bundle

The detached Ed25519 signature verifies the manifest using the included report-specific public key. It does not establish the identity of the founder or an external auditor. The SHA-256 entries bind the exact report and evidence files.

From this directory on a system with OpenSSL 3 and sha256sum:

```sh
openssl pkeyutl -verify -pubin -inkey REPORT-PUBLIC-KEY.pem -rawin -in SHA256SUMS.txt -sigfile REPORT-SIGNATURE.sig
sha256sum -c SHA256SUMS.txt
```

The test logs are recorded local results, not a certification. The source manifest identifies the reviewed snapshots; it does not include private keys or a production database.
