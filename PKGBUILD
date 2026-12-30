# Maintainer: Chris <goabonga@pm.me>

pkgname=files-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal file manager built on ctui'
arch=('x86_64' 'aarch64')
url='https://github.com/goabonga/files-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'file' 'libarchive' 'ffmpeg'
         'source-highlight' 'boost-libs' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11' 'boost')
checkdepends=('python')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# First release: run updpkgsums once v$pkgver is published on GitHub.
sha256sums=('1c38619801570474320f37fa23c93f25ef0f4c099fb2550ef5a84110cb1c3e68')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= all
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
