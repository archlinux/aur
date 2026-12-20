# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=aug-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="PDF and image editor: edit PDF text in its original font, move and remove elements, add text, shapes and notes, rearrange pages; annotate, crop and rotate images"
arch=(x86_64)
url="https://gitlab.com/bullbytes/aug"
license=(AGPL-3.0-or-later)
# Linked: dbus (desktop portal: system theme, file dialogs), dav1d (AVIF images).
# Loaded at run time: wayland, libxkbcommon, libglvnd (EGL/OpenGL).
# Run for downloading missing fonts: curl.
depends=(dbus dav1d wayland libxkbcommon libglvnd gcc-libs glibc curl)
optdepends=(
    'xdg-desktop-portal-gtk: Open/Save dialogs (or another portal backend with a file chooser, e.g. -kde, -gnome)'
    'libx11: run in X11 sessions'
    'libxcursor: run in X11 sessions'
    'libxi: run in X11 sessions'
    'libxrandr: run in X11 sessions'
)
provides=(aug)
conflicts=(aug)
# The binary is already stripped by CI (see the project's .gitlab-ci.yml),
# so there's nothing left for makepkg to strip and no debug info to split
# into a -debug package.
options=('!strip' '!debug')
# The default settings and key bindings (aug --default-config): pacman keeps a
# locally edited copy on upgrades.
backup=('etc/xdg/aug/config')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
source=(
    "aug-${pkgver}-x86_64::https://gitlab.com/api/v4/projects/bullbytes%2Faug/packages/generic/aug/${pkgver}/aug-x86_64"
    "LICENSE-${pkgver}::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/LICENSE"
    "aug-${pkgver}.1::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/man/aug.1"
    "aug-${pkgver}.desktop::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/data/aug.desktop"
    "aug-${pkgver}.config::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/data/config"
)
b2sums=('189ebe440ce2a4bb5f21327638470ed05260188cae114f608624a5fb8728287d28bb17a8a0c9f95d09799808d8ac77d2223794652008dbe2a04efb2a7657b03b'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'a15cd5866ed3e3bf9583df7cd1462ee4ed7c4599c139dd904e64c82cd745b615a567dc394d956144aeb5505c8d7bf997d98735726ce6318873ee355754ce76f1'
        '4741bf5b5942ac4c18a1b344eb8f7beeffaf02f551d14d36420dddd1b5d53ec5cbe3ce3b52a56df87a42a7fad3e9f9556c646726ace203511cbc6682f6fe55da'
        '28f7af466b27b6fb7a26cdeab61ca1a24bef38b2284c4565ff2de7b76232aa470c74b44ab73e30710e9328fc9a6665d6b7f63823dae202b2208c9054f680016a')

package() {
    install -Dm755 "aug-${pkgver}-x86_64"   "$pkgdir/usr/bin/aug"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "aug-${pkgver}.1"        "$pkgdir/usr/share/man/man1/aug.1"
    install -Dm644 "aug-${pkgver}.desktop"  "$pkgdir/usr/share/applications/aug.desktop"
    install -Dm644 "aug-${pkgver}.config"   "$pkgdir/etc/xdg/aug/config"
}
