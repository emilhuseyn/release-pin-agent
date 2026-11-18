# Release pin check: emilhuseyn/gonka@bugfix/libwa downloading gonka-ai/wasmvm@v2.2.10-gonka.1

**Verdict: PASS**. 3 assets, 3 pinned; 8 download sites, 0 without a checksum check. Release immutable: False. Files scanned: 200.

| Asset | SHA-256 (GitHub digest) | Pinned in |
|---|---|---|
| `libwasmvmstatic_darwin.a` | `8278b026293a...` | scripts/fetch-libwasmvm.sh |
| `libwasmvm_muslc.aarch64.a` | `07dfa9bcd829...` | scripts/fetch-libwasmvm.sh |
| `libwasmvm_muslc.x86_64.a` | `2939be2ccee1...` | scripts/fetch-libwasmvm.sh |

## Download sites without a checksum check

- none

## Suggested fixes (model-written)

1. Add SHA-256 checksum verification for libwasmvmstatic_darwin.a in scripts/fetch-libwasmvm.sh
2. Add SHA-256 checksum verification for libwasmvm_muslc.aarch64.a in scripts/fetch-libwasmvm.sh
3. Add SHA-256 checksum verification for libwasmvm_muslc.x86_64.a in scripts/fetch-libwasmvm.sh
4. Ensure all download sites are properly checked with checksum validation.
