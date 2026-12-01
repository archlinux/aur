# Maintainer: LargeModGames <LargeModGames@gmail.com>
pkgname=mavi-bin
_pkgname=mavi
pkgver=0.2.3
pkgrel=1
pkgdesc="MilkDrop presets for any music, drawn in your terminal (prebuilt binary)"
arch=('x86_64')
url="https://github.com/LargeModGames/mavi"
license=('MIT')
provides=("$_pkgname")
conflicts=("$_pkgname")
depends=('alsa-lib' 'pipewire' 'vulkan-icd-loader' 'gcc-libs' 'glibc')
options=('!strip' '!debug')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/mavi-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a25abaef50a8337abb8ad18d39e0d934716c06089c6a0cd290e8d799cf712302')

package() {
  install -Dm755 mavi "$pkgdir/usr/bin/mavi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
