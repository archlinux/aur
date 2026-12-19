# wowtype-pre-bin

WeChat-style pinyin input method for Fcitx5, tracking **pre-release** builds from [Gloridust/WowType](https://github.com/Gloridust/WowType).

## Packaging Notes

- Uses upstream `ubuntu24.04` `.deb` packages for both `x86_64` (`amd64`) and `aarch64` (`arm64`).
- Remaps `/usr/lib/<multiarch>/fcitx5/libwowtype.so` to `/usr/lib/fcitx5/libwowtype.so`.
- Tracks the latest non-draft GitHub `prerelease` matching `v*`, excluding non-app releases such as `nnlm-*`.
- Conflicts with `wowtype` (covers `wowtype`, `wowtype-bin`, and `wowtype-core`).

## Usage

```bash
# Quick setup
wowtype-config --setup

# Open settings GUI (requires python-gobject, gtk4, libadwaita)
wowtype-config

# Diagnostics
wowtype-check
```
