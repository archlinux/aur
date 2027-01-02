# armbian-imager (Arch Linux PKGBUILD)

Arch Linux `PKGBUILD` that builds **Armbian Imager**, a tool for flashing
Armbian OS images to SD cards and USB drives
([armbian/imager](https://github.com/armbian/imager)), from source.

The AUR also has
[armbian-imager-bin](https://aur.archlinux.org/packages/armbian-imager-bin) by
MrRedstonia, which repackages the official `.deb`. Only one of the two can be
installed at a time.

## Building & installing

```bash
git clone https://github.com/FoxKyong/aur-armbian-imager.git
cd aur-armbian-imager
makepkg -si
```

All dependencies come from the official repositories. The Rust crates and npm
packages needed for the build are downloaded in `prepare()` and checked against
the hashes in upstream's lock files. Install scripts of the npm packages are not
run.

Tested on 2027-01-02 on Arch Linux (KDE Plasma, Wayland, NVIDIA): the window
opens and writing an image to a card works.

If the window stays blank, try
`WEBKIT_DISABLE_DMABUF_RENDERER=1 armbian-imager`.

## Differences from the official build

- The binary is built by plain `cargo`. The Tauri CLI, a prebuilt binary from
  npm, is not used.
- The list of libraries in the About window is made by Arch's `cargo-about`
  instead of a downloaded prebuilt one (`system-cargo-about.patch`).
- The GStreamer plugin from the official `.deb` is left out. It is a prebuilt
  file that the Tauri CLI adds for playing media, and the application plays none.
- The application does not update itself; new versions come through pacman.

## Updating to a new version

Upstream keeps only the last few releases and deletes the older ones together
with their tags, so the source is pinned to a commit. To bump:

1. Set `pkgver` and `_commit`:
   `git ls-remote --tags https://github.com/armbian/imager.git`
2. `updpkgsums`
3. Compare `src-tauri/tauri.conf.json` with the previous version: new files for
   the `.deb` belong in `package()` too.
4. `makepkg -f`
5. `makepkg --printsrcinfo > .SRCINFO`

## License

The packaging files in this repository are licensed under [0BSD](LICENSE).
Armbian Imager is licensed under GPL-2.0-or-later.
