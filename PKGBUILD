# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=glas-pdf-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="PDF and image editor: edit PDF text in its original font, move and remove elements, add text, shapes and notes, rearrange pages; annotate, crop and rotate images"
arch=(x86_64)
url="https://gitlab.com/bullbytes/glas-pdf"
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
b2sums=('50a8cf5044e326562f85d97a746138db4e3f5a77ce5df8255858566c66bc4317455310d2bb44e4e1b4b746387897bbaea15b4258630d9c61052d91215a101e34'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'ded32e319550c4feadc90f088a4aa5e3c51f64b5bd9212d5c651a410641f38762432c4aec043e2186c2742ed720fbdefb24efbb55db9cb7a7d172c6694a1ff9f'
        '6f47082a4658d60e1eccc6fbf77cf3edee9034862ff5841c26cf0e75187d1e85fd1ee1dc251344846d85de43666eab7a4ec6ff5dbc91bc00d32dc8acf4faafba')

package() {
    install -Dm755 "glas-pdf-${pkgver}-x86_64"   "$pkgdir/usr/bin/glas-pdf"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "glas-pdf-${pkgver}.1"        "$pkgdir/usr/share/man/man1/glas-pdf.1"
    install -Dm644 "glas-pdf-${pkgver}.desktop"  "$pkgdir/usr/share/applications/glas-pdf.desktop"
}
