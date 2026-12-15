# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=aug-bin
pkgver=0.11.0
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
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
source=(
    "aug-${pkgver}-x86_64::https://gitlab.com/api/v4/projects/bullbytes%2Faug/packages/generic/aug/${pkgver}/aug-x86_64"
    "LICENSE-${pkgver}::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/LICENSE"
    "aug-${pkgver}.1::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/man/aug.1"
    "aug-${pkgver}.desktop::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/data/aug.desktop"
)
b2sums=('161616e29f4d7bbc85293d0c21e7801e4056a3a97bfe4651f31d8ca9dbd54af49f4d6c0a81c441a9f287c0d7bea7578e518941be9b5709514d88a55515c3ff66'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '95e3411f93158f2efca6914ae454273e61bfd05132661daf098555cab797baf68aa002d31f93235ddc5570fbb280a1db8b900c966ce378750d01eeea1b15f83e'
        '4741bf5b5942ac4c18a1b344eb8f7beeffaf02f551d14d36420dddd1b5d53ec5cbe3ce3b52a56df87a42a7fad3e9f9556c646726ace203511cbc6682f6fe55da')

package() {
    install -Dm755 "aug-${pkgver}-x86_64"   "$pkgdir/usr/bin/aug"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "aug-${pkgver}.1"        "$pkgdir/usr/share/man/man1/aug.1"
    install -Dm644 "aug-${pkgver}.desktop"  "$pkgdir/usr/share/applications/aug.desktop"
}
