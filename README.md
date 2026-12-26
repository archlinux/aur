# vostop-bin

Install the prebuilt Arch Linux x86_64 archive from the
[Vostop release](https://github.com/alexindigo/vostop/releases).
It requires Qt 6.12 or newer and includes the desktop launcher, widgets,
panels, themes and layouts.

Install `qt6-topqml` 0.3.0 or newer from the AUR first. With `base-devel`
installed, run `makepkg -si` here. Choose only one of `vostop`,
`vostop-git` and `vostop-bin`.

## Maintenance

Copy `pre-commit.sh` to `.git/hooks/pre-commit` on a fresh clone. The hook
regenerates `.SRCINFO` and runs `namcap` in rootless Podman when `PKGBUILD`
is staged. Verify the release asset's SHA-256 and Qt requirements before
updating the recipe.
