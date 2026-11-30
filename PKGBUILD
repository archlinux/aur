# Maintainer: LargeModGames <LargeModGames@gmail.com>
pkgname=mavi-bin
_pkgname=mavi
pkgver=0.2.2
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
sha256sums_x86_64=('06de50da5d306a010934eeca1c0c75316e77bde2afcd93411b6d10f0214a2240')

package() {
  install -Dm755 mavi "$pkgdir/usr/bin/mavi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
