# Maintainer: Random New World project <starch@sirstarch.com>
pkgname=eu5-random-new-world-bin
pkgver=1.4.0
pkgrel=1
pkgdesc='Procedural continent generator for Europa Universalis V'
arch=('x86_64')
url='https://github.com/Sir-Starch/eu5-random-new-world'
license=('MPL-2.0')
depends=('bash' 'glibc')
provides=('eu5-random-new-world')
conflicts=('eu5-random-new-world')
options=('!strip' '!debug')
_appimage="RandomNewWorld-${pkgver}-x86_64.AppImage"
source_x86_64=("${url}/releases/download/v${pkgver}/${_appimage}")
sha256sums_x86_64=('38a800f5683b5e06286c0718ff93d5e57a76c00a8783bd56135a42d9ac3e09be')

prepare() (
    cd "$srcdir"
    local work
    work=$(mktemp -d "$srcdir/.rnw-appimage.XXXXXX")
    trap 'rm -rf -- "$work"' EXIT
    install -m755 "./${_appimage}" "$work/image"
    cd "$work"
    ./image --appimage-extract >/dev/null
    rm -rf -- "$srcdir/$pkgname.AppDir"
    mv squashfs-root "$srcdir/$pkgname.AppDir"
)

package() {
    cd "$srcdir/$pkgname.AppDir/usr"
    install -d "$pkgdir/usr/lib" "$pkgdir/usr/share"
    cp -a lib/random-new-world "$pkgdir/usr/lib/"
    cp -a share/applications share/icons "$pkgdir/usr/share/"
    install -Dm755 bin/random-new-world "$pkgdir/usr/bin/random-new-world"
    install -Dm644 lib/random-new-world/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
