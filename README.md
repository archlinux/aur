# 📦 LazyDB for Arch Linux

This AUR recipe packages the official **x86_64** and **aarch64** Linux binaries of [LazyDB](https://github.com/yelog/lazydb), a terminal database client with MCP support.

## 📥 Installation

```bash
paru -S lazydb-bin
lazydb --version
```

## 🔧 Update the package

Register an SSH public key with the AUR maintainer account and verify the AUR host key against the [official fingerprints](https://aur.archlinux.org/). From this checkout, run as a regular user with **`base-devel`**, Git, curl, jq, and the dependencies in `PKGBUILD` installed:

```bash
./update-aur.sh --dry-run
./update-aur.sh
```

The updater waits for the public release of the latest stable tag, verifies the SHA-256 digests for both architectures, and builds the package for the host architecture before committing and pushing. If the push fails, fix the reported issue and rerun the updater; do not force-push.
