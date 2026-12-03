# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-swap
pkgver=1.4.0
pkgrel=1
pkgdesc="Switch between Claude Code accounts with rate-limit rotation and a usage dashboard"
arch=('any')
url="https://github.com/realiti4/claude-swap"
license=('MIT')
depends=('python' 'python-textual' 'python-truststore')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/c/claude_swap/claude_swap-${pkgver}.tar.gz")
sha256sums=('c0a0e61ddd3a0ddd81033a11671ce97d0da8efa289d1b7654ea3d50f8806c19d')

build() {
  cd "claude_swap-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "claude_swap-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
