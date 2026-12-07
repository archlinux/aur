# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=keycap-git
pkgver=0.1.0.r0.g2d1ccfe
pkgrel=1
pkgdesc='Hyprland keybinds drawn on a keyboard (GTK4), built from git'
arch=('x86_64')
url='https://github.com/TheKrewApp/keycap'
license=('BSD-3-Clause')
depends=('glibc' 'gtk4')
optdepends=('hyprland: the binds it shows')
makedepends=('git' 'go')
provides=('keycap')
conflicts=('keycap' 'keycap-bin')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  # Before the first tag there is nothing to describe: count the commits instead.
  local v
  if v=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s' "$v" | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
  else
    printf "0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$pkgname"
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}" GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -ldflags "-X main.version=$pkgver" -o keycap .
}

package() {
  cd "$pkgname"
  install -Dm755 keycap "$pkgdir/usr/bin/keycap"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/keycap/README.md"
}
