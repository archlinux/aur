# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-swap
pkgver=1.6.0
pkgrel=1
pkgdesc="Switch between Claude Code accounts with rate-limit rotation and a usage dashboard"
arch=('any')
url="https://github.com/realiti4/claude-swap"
license=('MIT')
depends=('python' 'python-textual' 'python-truststore')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/c/claude_swap/claude_swap-${pkgver}.tar.gz")
sha256sums=('9c14ecb57c7161b610f2dd13e944f9611fc4439293b13080bd64e57cb508bb87')

build() {
  cd "claude_swap-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "claude_swap-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
