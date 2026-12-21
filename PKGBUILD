# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=amass-wizard
pkgver=0.2.0
pkgrel=1
pkgdesc="Interactive install, credential import and live-validation wizard for OWASP Amass v5"
arch=('any')
url="https://github.com/legitbizXYZ/amass-wizard"
license=('MIT')
depends=('bash' 'jq' 'go-yq' 'curl')
optdepends=('amass: the tool this wizard configures (AUR)')
source=("$pkgname-$pkgver.tar.gz::https://github.com/legitbizXYZ/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2e3ce132b74ac486695079be0c6c926f20f920cb4aeae75630107cad1363ffe4')

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 amass_wizard.sh "$pkgdir/usr/bin/amass-wizard"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
