# Maintainer: Sanidhya Kumar Verma <sanidhyyy@gmail.com>
pkgname=infinix-mecha-bar
_github_repo='infinix-gtbook-mecha-bar'
pkgver=0.1.2
pkgrel=1
pkgdesc='Unofficial Linux CLI for Infinix GT Book rear Mecha bar (UART)'
arch=('any')
url="https://github.com/sanidhyy/$_github_repo"
license=('MIT')
depends=('python' 'python-pyserial')
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
options=('!strip')
install=infinix-mecha-bar.install
source=("$_github_repo-$pkgver.tar.gz::https://github.com/sanidhyy/$_github_repo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('350b64fb8e5c7e85da7ff1aedfeb666623df68d211b9f283b99a1bb1c23e8f9a')

build() {
  cd "$_github_repo-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_github_repo-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 aur/99-infinix-mecha-bar.rules "$pkgdir/usr/lib/udev/rules.d/99-infinix-mecha-bar.rules"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
