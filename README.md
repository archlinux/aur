# Jubbio for Arch Linux (`jubbio-bin`)

Desktop client for [Jubbio](https://jubbio.com) (community chat and voice platform) packaged for Arch Linux and Arch-based distributions.

Upstream is open source ([jubbio/jubbio](https://github.com/jubbio/jubbio), AGPL-3.0). This package repackages the official `Jubbio.deb` that upstream's GitHub Actions pipeline builds and publishes on every GitHub release.

## Why the `.deb` and not the AppImage

Upstream publishes an AppImage, a `.deb` and an `.rpm`. The `.deb` is repackaged because:

- The AppImage updates itself by overwriting its own file, which does not belong in a pacman-managed install. With a deb/rpm install the app only shows the update address, so pacman stays in charge.
- The payload is a plain `/usr` tree (binary, desktop entry, hicolor icon), so it uses the system WebKitGTK and GTK instead of a bundled runtime.

## Features

- Native desktop client (Rust, GPUI), with voice, video and screen sharing over WebRTC.
- Installs the upstream `Jubbio` binary, desktop entry, icon and `jubbio://` protocol handler.
- Adds a lowercase `jubbio` launcher symlink.
- Automated release tracking: `nvchecker` follows the latest upstream GitHub release.

## Repository Files

- `PKGBUILD`: Arch Linux package build recipe.
- `.SRCINFO`: Package metadata for the Arch User Repository (AUR).
- `.nvchecker.toml`: Tracks new upstream GitHub releases (`jubbio/jubbio`, tags like `v4.1.9`).
- `.gitignore`: Ignores source archives and built packages.

## Installation

### Using an AUR Helper

```bash
paru -S jubbio-bin
# or
yay -S jubbio-bin
```

### Manual Installation

```bash
git clone https://aur.archlinux.org/jubbio-bin.git
cd jubbio-bin
makepkg -si
```

## Usage

Launch **Jubbio** from your application menu, or from a terminal:

```bash
Jubbio
# or
jubbio
```

## Optional dependencies

| Package | Enables |
| --- | --- |
| `libva` | Hardware accelerated video encoding/decoding (VA-API) |
| `nvidia-utils` | NVENC/NVDEC hardware video codecs on NVIDIA GPUs |
| `pipewire` | Screen sharing and camera capture through PipeWire |
| `libpulse` | PulseAudio audio backend |
| `gnome-keyring` | Secure storage for saved sign-ins (any Secret Service provider works) |

## Automated Version Checking (`nvchecker`)

```bash
nvchecker -c .nvchecker.toml
```

To update checksums and `.SRCINFO` after a version bump:

```bash
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

In the main repository this is done automatically by `scripts/update.sh` (GitHub Actions, daily).

## Licensing

The Jubbio code is licensed under the [GNU AGPL v3](https://github.com/jubbio/jubbio/blob/main/LICENSE); third-party notices are installed to `/usr/share/licenses/jubbio-bin/`. The name "Jubbio", its logos and app icons are trademarks of their owner and are not covered by the code license.
The `PKGBUILD` itself is MIT licensed (see `LICENSE`).
