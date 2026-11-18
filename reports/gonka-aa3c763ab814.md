# Release pin check: gonka-ai/gonka@aa3c763ab814 downloading gonka-ai/wasmvm@v2.2.10-gonka.1

**Verdict: FAIL**. 3 assets, 2 pinned; 8 download sites, 4 without a checksum check. Release immutable: False. Files scanned: 200.

| Asset | SHA-256 (GitHub digest) | Pinned in |
|---|---|---|
| `libwasmvmstatic_darwin.a` | `8278b026293a...` | **not pinned** |
| `libwasmvm_muslc.aarch64.a` | `07dfa9bcd829...` | scripts/fetch-libwasmvm.sh |
| `libwasmvm_muslc.x86_64.a` | `2939be2ccee1...` | scripts/fetch-libwasmvm.sh |

## Download sites without a checksum check

- `inference-chain/Makefile:53`: `@curl -L -o /tmp/wasmvm-static/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL)`
- `inference-chain/Makefile:261`: `curl -L -o /lib/wasmvm-static/libwasmvm_muslc.x86_64.a $(WASMVM_STATIC_LINUX_X64_URL) && \`
- `inference-chain/Makefile:278`: `curl -L -o /lib/wasmvm-static/libwasmvm_muslc.aarch64.a $(WASMVM_STATIC_LINUX_ARM64_URL) && \`
- `inference-chain/Makefile:297`: `curl -L -o /tmp/wasmvm-static-$(OS)-$(ARCH)/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL); \`

## Suggested fixes (model-written)

1. Add SHA-256 checksum to "libwasmvmstatic_darwin.a" in the consumer repo.
2. Ensure "libwasmvm_muslc.x86_64.a" and "libwasmvm_muslc.aarch64.a" are pinned in "scripts/fetch-libwasmvm.sh".
3. Verify that the download sites for "libwasmvm_static_darwin.a" are properly checked in "inference-chain/Makefile".
4. Confirm that the URLs for "libwasmvm_muslc.x86_64.a" and "libwasmvm_muslc.aarch64.a" are correctly specified in "inference-chain/Makefile".
