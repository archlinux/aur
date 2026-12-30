# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=searxngr
pkgver=0.10.1
pkgrel=1
pkgdesc="SearXNG search from the command line, inspired by ddgr and googler"
arch=('any')
url="https://github.com/scross01/searxngr"
license=('MIT')
depends=('python' 'python-babel' 'python-beautifulsoup4' 'python-dateutil' 'python-html2text' 'python-httpx' 'python-prompt_toolkit' 'python-pyperclip' 'python-rich' 'python-xdg-base-dirs')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/scross01/searxngr/archive/v${pkgver}.tar.gz")
sha256sums=('8d3b0701a916835ff0f048dc483f99fad3b93bbffd7ca66714d2c356d0465826')

build() {
  cd "searxngr-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "searxngr-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
