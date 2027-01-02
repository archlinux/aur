# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=doxxx
pkgver=1.8.0.1
pkgrel=1
pkgdesc="Local-first OSINT CLI for usernames, emails and phones, with recursive pivots and an MCP server"
arch=('any')
url="https://github.com/legitbizXYZ/doxxx"
license=('MIT')
depends=('python' 'python-httpx' 'python-h2' 'python-brotli' 'python-zstandard' 'python-curl_cffi'
         'python-socksio' 'python-colorama' 'python-phonenumbers' 'python-rich')
makedepends=('python-build' 'python-installer' 'python-flit-core')
optdepends=('python-reportlab: PDF reports'
            'python-pillow: PDF reports'
            'python-svglib: PDF reports')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$pkgname-$pkgver.tar.gz")
sha256sums=('aefd42e7a1c69ed2fb10f739fa95ed387d6e446342eaec62b4cece909cc90ba3')

prepare() {
  cd "$pkgname-$pkgver"
  # upstream caps flit_core below the version Arch ships
  sed -i 's/"flit_core *>=3.2,<4"/"flit_core>=3.2"/' pyproject.toml
}

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
