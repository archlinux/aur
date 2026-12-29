# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname=ansible-security-scanner
pkgver=0.1.45
pkgrel=1
pkgdesc='Static security scanner (SAST) for Ansible playbooks, roles, and collections.'
url='https://github.com/cpeoples/ansible-security-scanner'
depends=(python python-jinja python-yaml)
optdepends=('python-httpx: for --github-comment / --gitlab-comment support')
makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools'
  'python-hatchling'
  'python-hatch-vcs'
)
license=(Apache-2.0)
arch=('any')
source=(https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname//-/_}/${pkgname//-/_}-$pkgver.tar.gz)
sha256sums=('f687ec3d670ba26a886f2526b72dbbeed1c0dcb17c6d536cc4750fe5490986b6')

build() {
  cd "${pkgname//-/_}-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname//-/_}-$pkgver"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim:set ts=2 sw=2 et
