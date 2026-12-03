# Maintainer: Matheus Fillipe <matheus.fillipe@syte.ms>
pkgname=diffler-bin
pkgver=0.24.1
pkgrel=1
pkgdesc="Terminal code review for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/matheusfillipe/diffler"
license=('MIT' 'Apache-2.0')
provides=('diffler')
conflicts=('diffler')
source_x86_64=("diffler-$pkgver-x86_64.tar.gz::https://github.com/matheusfillipe/diffler/releases/download/v0.24.1/diffler-v0.24.1-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("diffler-$pkgver-aarch64.tar.gz::https://github.com/matheusfillipe/diffler/releases/download/v0.24.1/diffler-v0.24.1-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('4514a7f2ed57959477e90d43093a4512bc2cfb9d0374945b8bbdceba302b42d5')
sha256sums_aarch64=('1183ba2e8003bc884ec90154c29d9a8b1bb3adc1e8bf11659fb9fbdc84a87521')

package() {
  local triple
  case "$CARCH" in
    x86_64) triple="x86_64-unknown-linux-musl" ;;
    aarch64) triple="aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "diffler-v0.24.1-$triple/diffler" "$pkgdir/usr/bin/diffler"
  install -Dm644 "diffler-v0.24.1-$triple/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "diffler-v0.24.1-$triple/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
