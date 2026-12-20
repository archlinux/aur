# OpenHack for Arch Linux (`openhack-bin`)

[OpenHack](https://openhack.com) is a local AI security scanner. It reviews source code and pentests running web apps you are authorized to test, and shows findings in a browser dashboard (`http://127.0.0.1:6969`) or in the terminal. This package repackages the official prebuilt Linux archives from [openhackai/OpenHack](https://github.com/openhackai/OpenHack) (AGPL-3.0).

## Notes

- Installs the standalone `openhack` executable to `/usr/bin`. It embeds its own Bun runtime, dashboard and pentest engine, so the only dependency is `glibc` (musl/Alpine is not supported upstream).
- Source scans need an AI provider (API key, or an installed and signed-in Codex / Claude Code CLI). Pentests also need Docker: install the optional `docker` package and make sure the daemon runs and your user may use it.
- Updates come from pacman. OpenHack's own `openhack update` and the dashboard Update button need write access to the executable's folder, so they are disabled under `/usr/bin`; the dashboard may still announce new versions.
- `options=('!strip')` is required: the application is appended to the binary, and stripping would destroy it.
- Built for `x86_64` and `aarch64`. Upstream's release notes say the Linux arm64 build was not run by hand.
- Upstream publishes a `.sha256` file next to each archive; the checksums in the `PKGBUILD` match them.

## Repository Files

- `PKGBUILD`: Arch Linux package build recipe.
- `.SRCINFO`: Package metadata for the Arch User Repository (AUR).
- `.nvchecker.toml`: Tracks new upstream GitHub releases (`openhackai/OpenHack`, tags like `v2.1.1`).
- `.gitignore`: Ignores source archives and built packages.

## Installation

```bash
paru -S openhack-bin
# or
yay -S openhack-bin
```

Manual:

```bash
git clone https://aur.archlinux.org/openhack-bin.git
cd openhack-bin
makepkg -si
```
