# Maintainer: Shimi Chen <shimi dot chen at gmail dot com>
pkgname=python-yahooquery
_name=${pkgname#python-}
pkgver=3.8.1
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
sha256sums=('89a11fbfd2b81a657b3a145692347dfbe677cf788674560924abffb3d56e251f')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}

