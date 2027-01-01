# ivaldimaps (Arch Linux PKGBUILD)

Arch Linux `PKGBUILD` that builds **ivaldimaps**, which makes offline hiking
maps from OpenStreetMap on your own computer, with contour lines and marked
trails: as PMTiles, for Garmin devices and for Meshtastic devices with a
colour display
([FoxKyong/ivaldimaps](https://github.com/FoxKyong/ivaldimaps)).

This is the package for the AUR,
[`ivaldimaps`](https://aur.archlinux.org/packages/ivaldimaps), kept by the
author of ivaldimaps. The same repository is pushed to both places.

## What you get

- `ivaldi` — the program, for the command line. Without a command it opens a
  window in the browser. `ivaldi help` shows everything.
- the launcher entry and the icon. Started from there, `ivaldi` puts maps and
  downloads into `~/ivaldimaps`; the window can change the folder. Started in
  a terminal, it uses the folder where you are.
- the README with pictures in `/usr/share/doc/ivaldimaps/`

Built from the release tarball on GitHub. Only the modules pinned in
upstream's `go.sum` are used.

## Building & installing

From the AUR, with any AUR helper:

```bash
yay -S ivaldimaps
```

Or from this repository:

```bash
git clone https://github.com/FoxKyong/aur-ivaldimaps.git
cd aur-ivaldimaps
makepkg -si
```

`go` is the only build dependency. `check()` runs the whole upstream test
suite; `makepkg --nocheck` skips it.

Built without cgo (`CGO_ENABLED=0`), like the releases of upstream: with it, a
C library would get into the program that `THIRD_PARTY_LICENSES.txt` does not
list.

The package was built and tested on x86_64. ivaldimaps itself also runs on
aarch64 (Raspberry Pi CM5) and on riscv64 (Orange Pi RV2 with Debian 13, built
there from source), but the package was not built on them yet. For armv7h the
program was only cross-compiled.

## Updating to a new version

Upstream tags every release on GitHub as `v<version>`. To bump:

1. Set `pkgver` to the new version and `pkgrel=1`.
2. Regenerate the checksums: `updpkgsums` (from `pacman-contrib`).
3. Regenerate metadata: `makepkg --printsrcinfo > .SRCINFO`.
4. Verify it builds and passes `namcap PKGBUILD *.pkg.tar.zst`: `makepkg -f`.
5. Commit, then push to both remotes:

   ```bash
   git push github main
   git push aur main:master
   ```

The AUR only accepts the `master` branch.

## License

ivaldimaps is licensed under **GPL-3.0-or-later** (see `LICENSE` in the
upstream repository). This repository contains only the packaging recipe;
the source code is downloaded from GitHub during the build.

The packaging files here (`PKGBUILD`, `.SRCINFO`, `ivaldimaps.desktop`, this
README) are under the **0BSD** license (see `LICENSE`), as the AUR submission
guidelines recommend for package sources.
