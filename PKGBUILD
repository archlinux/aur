# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=glas-pdf-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="PDF editor: edit text in its original font, move and remove elements, insert images, sticky notes"
arch=(x86_64)
url="https://gitlab.com/bullbytes/glas-pdf"
license=(AGPL-3.0-or-later)
# Linked: dbus (desktop portal: system theme, file dialogs), dav1d (AVIF images).
# Loaded at run time: wayland, libxkbcommon, libglvnd (EGL/OpenGL).
depends=(dbus dav1d wayland libxkbcommon libglvnd gcc-libs glibc)
optdepends=(
    'xdg-desktop-portal-gtk: Open/Save dialogs (or another portal backend with a file chooser, e.g. -kde, -gnome)'
    'libx11: run in X11 sessions'
    'libxcursor: run in X11 sessions'
    'libxi: run in X11 sessions'
    'libxrandr: run in X11 sessions'
)
provides=(glas-pdf)
conflicts=(glas-pdf)
# The binary is already stripped by CI (see the project's .gitlab-ci.yml),
# so there's nothing left for makepkg to strip and no debug info to split
# into a -debug package.
options=('!strip' '!debug')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
source=(
    "glas-pdf-${pkgver}-x86_64::https://gitlab.com/api/v4/projects/89987681/packages/generic/glas-pdf/${pkgver}/glas-pdf-x86_64"
    "LICENSE-${pkgver}::https://gitlab.com/bullbytes/glas-pdf/-/raw/v${pkgver}/LICENSE"
    "glas-pdf-${pkgver}.1::https://gitlab.com/bullbytes/glas-pdf/-/raw/v${pkgver}/man/glas-pdf.1"
    "glas-pdf-${pkgver}.desktop::https://gitlab.com/bullbytes/glas-pdf/-/raw/v${pkgver}/data/glas-pdf.desktop"
)
b2sums=('95d1b2aabb73b3dde93aa40e05447fc2c37d43d6c4dea407904d5d4c6a9567a1c26a34662ebb00b139fb9035ce8a5b64d067cd089bd72b82eeaa70d583a69eef'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'e674bd3cf39c1c8ab36019d346df05be5b4ff31d438638d818ddffdf09b79df21a3e40ff203db1dc5621239d24f79f4f6b12d3cdff18f8b944e270376ac03ca9'
        'b4ff81b1e055fb7742ae6b598a79d18295d41b248731c07f7d9e3ec45202e2f2b02c9c381e224a32cc1eae849b80a311c342a4050931860903a0cdb9952d26f3')

package() {
    install -Dm755 "glas-pdf-${pkgver}-x86_64"   "$pkgdir/usr/bin/glas-pdf"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "glas-pdf-${pkgver}.1"        "$pkgdir/usr/share/man/man1/glas-pdf.1"
    install -Dm644 "glas-pdf-${pkgver}.desktop"  "$pkgdir/usr/share/applications/glas-pdf.desktop"
}
