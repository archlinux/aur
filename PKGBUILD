# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-swap
pkgver=1.5.0
pkgrel=1
pkgdesc="Switch between Claude Code accounts with rate-limit rotation and a usage dashboard"
arch=('any')
url="https://github.com/realiti4/claude-swap"
license=('MIT')
depends=('python' 'python-textual' 'python-truststore')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/c/claude_swap/claude_swap-${pkgver}.tar.gz")
sha256sums=('89e8ff9f96c37e0715ee35c2ded8a297ec5e7195cbe1c265285e0a8d16196a84')

build() {
  cd "claude_swap-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "claude_swap-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
