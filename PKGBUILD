# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=glas-pdf-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="PDF and image editor: edit PDF text in its original font, move and remove elements, add text, shapes and notes, rearrange pages; annotate, crop and rotate images"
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
b2sums=('74cd0ea03e775e259319647ec9bcd4297ba192fa0e02787aa2f5c76bd0563201fe92071d3cc0e8a4b04f4c6836a9b870f6d01546fb68c98544401fe230cc084b'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'dc3df223b750472c5ce06ef869b36a799ba116b2e812d027cdbeabc8cfbcc623c8f524222421543f0929246a775fd79b6d5dbd395ad5ab897e28daceab16fb64'
        '43a859b59e416106b8f314d092fdef501444a3625f4ce00c61383a6c0d5ac35a7d8731e83aeeada15952ebf97fbf616bf5fed47b773e09415b9f795b9bb4dc0f')

package() {
    install -Dm755 "glas-pdf-${pkgver}-x86_64"   "$pkgdir/usr/bin/glas-pdf"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "glas-pdf-${pkgver}.1"        "$pkgdir/usr/share/man/man1/glas-pdf.1"
    install -Dm644 "glas-pdf-${pkgver}.desktop"  "$pkgdir/usr/share/applications/glas-pdf.desktop"
}
