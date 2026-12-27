# Maintainer: Amin Vakil <info AT aminvakil DOT com>

_pkgname=FreeHand
pkgname=freehand
pkgver=0.2.0
pkgrel=1
pkgdesc="AI agent harness with model-managed context and terminal and web interfaces"
arch=('any')
url="https://github.com/microsoft/FreeHand"
license=('MIT' 'Apache-2.0' 'ISC' 'CC0-1.0')
depends=(
  'git'
  'python-anthropic'
  'python-prompt_toolkit'
  'python-rich'
)
makedepends=('python-build' 'python-installer' 'python-setuptools')
optdepends=(
  'github-cli: pull request integration'
  'wl-clipboard: clipboard support on Wayland'
  'xclip: clipboard support on X11'
  'xdg-utils: open files and URLs'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('284c8d6c6f57253203a274f954c60dc53f79e44d8cdfad94097230fee4593270')

build() {
  cd "${_pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE THIRD_PARTY_NOTICES.md -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
