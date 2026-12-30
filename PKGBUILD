# Maintainer: rabfulton (GitHub) <noreply@github.com>

_pkgname=reelvault-qt
pkgname=reelvault-qt
pkgver=0.1.1.gcd8d147
pkgrel=1
pkgdesc="Browse and launch your local film collection (Qt 6)"
arch=('x86_64' 'aarch64')
url="https://github.com/rabfulton/reelvault-qt"
license=('MIT')
depends=('qt6-base' 'qt6-svg' 'sqlite')
makedepends=('git' 'cmake' 'gcc' 'pkgconf')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname" || {
    echo "1.0.0.r0.g0000000"
    return
  }

  local describe
  local rev
  local hash

  describe="$(git describe --tags --long --abbrev=7 2>/dev/null || true)"
  if [[ -n "$describe" ]]; then
    sed 's/^v//;s/-/./g' <<<"$describe"
    return
  fi

  rev="$(git rev-list --count HEAD 2>/dev/null || echo 0)"
  hash="$(git rev-parse --short=7 HEAD 2>/dev/null || echo 0000000)"
  echo "1.0.0.r${rev}.g${hash}"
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
  if [[ -f "$srcdir/$_pkgname/LICENSE" ]]; then
    install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
