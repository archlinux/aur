# 📦 ClipWire for Arch Linux

This AUR recipe packages the public x86_64 release of [ClipWire](https://github.com/fredjunior54/clipwire). It installs the executable, desktop launcher, and icon without configuring startup at login.

## 📥 Installation

```bash
paru -S clipwire-bin
```

For clipboard access, install **`wl-clipboard`** on Wayland or **`xclip`** on X11.

## 🔧 Update the package

Register an SSH public key with the AUR maintainer account and verify the AUR host key against the published Arch Linux fingerprints. Run these commands from this checkout as a regular user with **`base-devel`**, Git, curl, jq, and the dependencies in `PKGBUILD` installed:

```bash
./update-clipwire-bin.sh --dry-run
./update-clipwire-bin.sh
```

The updater checks the latest stable upstream tag and waits for the public release archive and SHA-256 digest. It verifies the sources and builds the package before committing or pushing. If the push fails, fix the reported issue and rerun; do not force-push.
