# Maintainer: Cicero Agustinho <agustinhoce@gmail.com>
# Maintainer: Dennis "Gyroplast" Herbrich <dennis.herbrich+codesign@veloxis.de> (AUR only)

_name=byten_verify
pkgname=python-byten-verify
pkgver=1.1.1
pkgrel=1
pkgdesc="Local forensic triage: hash sameness (BYTEN:PC-001), timestamp drift (BYTEN:TP-001), boleto and NF-e check digits"
arch=('any')
url='https://byten.com.br'
license=('MIT')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("https://github.com/CiceroAgustinho/byten-verify/releases/download/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('c8c7b57e887d67176e3dc8cf476aeabb22bf5e798ba0e684b4beefe7eb5de853')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  python -m unittest discover -s tests -v
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
