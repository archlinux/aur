# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=aug-bin
pkgver=0.12.0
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
b2sums=('2e5362f2bf274c3c925af1410e8b36489fa154aaa1913176b25e68bf8f404c96ed58caabd35a5abeb14f5d88da6cc0651e622bf7e85fd2df75670632b6ba9e15'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '974676ec485cc878499349f778c7a2a6210e313a853f4b4862895eedd7defd19c7ccdbcf1729af66e98dcaa2714d7847d7743f7a931ea7b1fa8cafc1db6bf36d'
        '4741bf5b5942ac4c18a1b344eb8f7beeffaf02f551d14d36420dddd1b5d53ec5cbe3ce3b52a56df87a42a7fad3e9f9556c646726ace203511cbc6682f6fe55da')

package() {
    install -Dm755 "aug-${pkgver}-x86_64"   "$pkgdir/usr/bin/aug"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "aug-${pkgver}.1"        "$pkgdir/usr/share/man/man1/aug.1"
    install -Dm644 "aug-${pkgver}.desktop"  "$pkgdir/usr/share/applications/aug.desktop"
}
