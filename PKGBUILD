# Maintainer: undefined-ux <undefined_1@outlook.com>
pkgname=lumine-capture-bin
pkgver=0.5.1
pkgrel=1
pkgdesc='Screenshot and annotation tool for Wayland with built-in OCR (prebuilt)'
arch=('x86_64')
url='https://github.com/Netflate/LumineCapture'
license=('MIT OR Apache-2.0' 'OFL-1.1')
depends=(glibc libgcc libpipewire libstdc++ libxkbcommon openssl zlib)
provides=("lumine-capture=$pkgver")
conflicts=('lumine-capture')
options=(!debug !strip)

_pkgfile="lumine-capture-${pkgver}-1-x86_64.pkg.tar.zst"
source=("$_pkgfile::$url/releases/download/v$pkgver/$_pkgfile")
sha256sums=('5a42ae509a16c3d0bf88c9a942dbb9ed40b74447d5f28e317dfd4253dde8d12e')

package() {
    cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"

    mv "$pkgdir/usr/share/licenses/lumine-capture" \
       "$pkgdir/usr/share/licenses/$pkgname"
}
