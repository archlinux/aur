# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=python-sqlite-vec-git
_srcname=sqlite-vec
pkgver=0.1.10+paperless.3.r4.g155c9f7
pkgrel=1
pkgdesc='SQLite vector search extension with Python bindings (Paperless fork)'
arch=('x86_64' 'aarch64')
url='https://github.com/stumpylog/sqlite-vec'
license=('Apache-2.0' 'MIT')
depends=('python' 'sqlite')
makedepends=('git' 'gcc' 'make')
provides=('python-sqlite-vec=0.1.10+paperless.3')
conflicts=('python-sqlite-vec')
source=("git+https://github.com/stumpylog/sqlite-vec.git#branch=paperless")
sha256sums=('SKIP')

pkgver() {
  cd "$_srcname"
  git describe --long --tags --abbrev=7 | sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/; s/-/+/g'
}

build() {
  cd "$_srcname"
  make loadable OMIT_SIMD=1
}

package() {
  cd "$_srcname"
  local site_packages
  site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  install -Dm755 dist/vec0.so "$pkgdir/usr/lib/sqlite-vec/vec0.so"
  install -d "$pkgdir$site_packages/sqlite_vec"
  cat > "$pkgdir$site_packages/sqlite_vec/__init__.py" <<'PY'
from pathlib import Path

_EXTENSION = Path("/usr/lib/sqlite-vec/vec0.so")

def load(connection):
    connection.load_extension(str(_EXTENSION))
PY
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
