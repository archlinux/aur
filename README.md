# vostop-git

Build [Vostop](https://github.com/alexindigo/vostop) from the latest
commit on `master`. The package includes the desktop launcher, widgets,
panels, themes and layouts.

Install `qt6-topqml` 0.3.0 or newer from the AUR first. With `base-devel`
installed, run `makepkg -si` here. The build uses Git, CMake and Qt 6.10
or newer. Choose only one of `vostop`, `vostop-git` and `vostop-bin`.

## Maintenance

`pkgver()` derives the version from the latest matching tag and commit.
Copy `pre-commit.sh` to `.git/hooks/pre-commit` on a fresh clone. The hook
regenerates `.SRCINFO` and runs `namcap` in rootless Podman when `PKGBUILD`
is staged. Update the launcher checksum when the desktop entry changes.
