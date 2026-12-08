# Maintainer: Luka Dornhecker <luka at fnord dot tech>

pkgname=weft-bin
_pkgname=weft
pkgver=0.3.1
pkgrel=1
pkgdesc='A fast, friendly waveform viewer for VCD, FST and GHW files (prebuilt)'
arch=('x86_64')
url='https://weft.fnord.tech/'
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('vulkan-driver: GPU rendering through Vulkan, else Weft falls back to OpenGL')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("https://github.com/lukad/weft/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('e8a2a61dfa7a307c5009d55e06cce5f0972cacaf4fa071c386e482cff9413295')

package() {
  cd "$_pkgname-$pkgver-linux-x86_64"
  install -Dm755 bin/weft "$pkgdir/usr/bin/weft"
  cp -R --no-preserve=ownership share "$pkgdir/usr/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
