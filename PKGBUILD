# Maintainer: Shimi Chen <shimi dot chen at gmail dot com>
pkgname=python-yahooquery
_name=${pkgname#python-}
pkgver=3.9.0
pkgrel=1
pkgdesc="Python wrapper for an unofficial Yahoo Finance API"
arch=('any')
url="https://github.com/dpguthrie/yahooquery"
license=('MIT')
depends=('python' 'python-certifi' 'python-curl_cffi' 'python-lxml' 'tzdata')
optdepends=('python-pandas: pandas DataFrame output'
            'python-polars: Polars DataFrame output'
            'python-protobuf: streaming quotes'
            'python-websockets: streaming quotes'
            'python-mcp: MCP server (yahooquery-mcp)'
            'python-pydantic: MCP server (yahooquery-mcp)')
makedepends=('python-build' 'python-hatchling' 'python-installer')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('376bd357e7dc99ac71dbdb3182453272e8b6e7ef6875a8d0f75d3ed24f243bb2')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}

