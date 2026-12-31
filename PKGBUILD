# Maintainer: Pablo Palazon <git@ppalazon.dev>

pkgname=openappa-bin
pkgver=0.53.0
pkgrel=1
pkgdesc="Deterministic guardrails for AI agents (OpenAPPA CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/archestra-ai/OpenAPPA"
license=('MIT')
depends=('glibc' 'libgcc')
provides=('openappa')
conflicts=('openappa' 'appa')
options=('!strip' '!debug')
source=("$pkgname-$pkgver-LICENSE.md::https://raw.githubusercontent.com/archestra-ai/OpenAPPA/v$pkgver/LICENSE.md")
source_x86_64=("appa-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/appa-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("appa-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/appa-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('4d699db022022acf51f959343e444444c98f0e3adc89e954489092981e1fd55a')
sha256sums_x86_64=('4c46781fdfc3098e7ae63dc6ebf37293a6ee66cf4d0f3f939a6e57e5f651650a')
sha256sums_aarch64=('478d37f86bbb3aad88ba95211524575a5b60e9a24d77a319b9abf3a4e416ecd2')

check() {
  ./appa --version | grep -Fx "appa $pkgver"
}

package() {
  install -Dm755 appa "$pkgdir/usr/bin/appa"
  install -Dm644 "$pkgname-$pkgver-LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
