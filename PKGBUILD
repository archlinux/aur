# Maintainer: rabfulton (GitHub) <noreply@github.com>

_pkgname=deskmd
pkgname=deskmd-git
pkgver=0.1.0.1.gc540a7b
pkgrel=1
pkgdesc="Lightweight standalone Qt 6 live Markdown editor"
arch=('x86_64' 'aarch64')
url="https://github.com/rabfulton/DeskMD"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg')
makedepends=('git' 'cmake' 'gcc')
provides=('deskmd')
conflicts=('deskmd')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname" || {
    echo "0.1.0.r0.g0000000"
    return
  }

  local describe
  local rev
  local hash

  describe="$(git describe --tags --long 2>/dev/null || true)"
  if [[ -n "$describe" ]]; then
    sed 's/^v//;s/-/./g' <<<"$describe"
    return
  fi

  rev="$(git rev-list --count HEAD 2>/dev/null || echo 0)"
  hash="$(git rev-parse --short HEAD 2>/dev/null || echo 0000000)"
  echo "0.1.0.r${rev}.g${hash}"
}

build() {
  cmake -B build -S "$srcdir/$_pkgname" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build --parallel
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
