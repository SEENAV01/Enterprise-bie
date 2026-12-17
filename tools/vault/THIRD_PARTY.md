# The vault page's third-party code

`restore.html` carries, inside one `<script>`, a bundle of:

| Package | Version | Licence |
| --- | --- | --- |
| age-encryption (the age authors) | 0.3.1 | BSD-3-Clause |
| @noble/ciphers | 2.5.0 | MIT |
| @noble/curves | 2.5.0 | MIT |
| @noble/hashes | 2.5.0 | MIT |
| @noble/post-quantum | 0.5.4 | MIT |
| @scure/base | 2.5.1 | MIT |

It was built with `esbuild 0.25.0` from `export { Encrypter, Decrypter, generateX25519Identity, identityToRecipient,
armor } from "age-encryption"` (`--bundle --minify --format=iife --global-name=ageLib --legal-comments=eof`). The
licence notices are at the end of the bundle. The machine side seals with pyrage 1.4.0 (MIT, Rust's rage). Both
implement age v1 (https://age-encryption.org/v1), and each opens the other's files; tested on 17 December 2026.
