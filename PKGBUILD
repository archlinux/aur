# Maintainer: Radim Vančo (FoxKyong) <radim.vanco@jifox.cz>

pkgname=ivaldimaps
pkgver=1.5.0
pkgrel=1
pkgdesc='Make offline hiking maps from OpenStreetMap as PMTiles, for Garmin and for Meshtastic devices'
arch=('x86_64' 'aarch64' 'armv7h' 'riscv64')
url='https://github.com/FoxKyong/ivaldimaps'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'xdg-utils')
makedepends=('go')
# There is nothing for a debug package: -trimpath takes the paths of the sources away.
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'ivaldimaps.desktop')
sha256sums=('f69eb8b110ea3e51a06ec098068d465788f5094439e927125daa7ed9e471d244'
            '35c93cc5ee43c0fefec4eabad0997a51dbdaf5e26007c373fa52d440fe21ef50')

_goenv() {
  export GOPATH="$srcdir/go"
  # Without cgo it is the same program as in the releases of upstream. With it,
  # a C library would get in that THIRD_PARTY_LICENSES.txt does not list.
  export CGO_ENABLED=0
  export GOFLAGS='-trimpath -mod=readonly -modcacherw'
  # Go makes a PIE without a C linker on these two only.
  case "$CARCH" in
    x86_64|aarch64) GOFLAGS+=' -buildmode=pie -ldflags=-bindnow' ;;
  esac
}

prepare() {
  cd "$pkgname-$pkgver"
  _goenv
  go mod download
}

build() {
  cd "$pkgname-$pkgver"
  _goenv
  go build -o ivaldi .
}

check() {
  cd "$pkgname-$pkgver"
  _goenv
  local skip=
  # These round once where x86_64 rounds twice, and TestClip of 1.5.0 wants a
  # zero and not -0.0000000000000006. The maps have whole numbers. Fixed after 1.5.0.
  case "$CARCH" in
    aarch64|riscv64) skip='^TestClip$' ;;
  esac
  go test -skip "$skip" .
}

package() {
  install -Dm644 ivaldimaps.desktop -t "$pkgdir/usr/share/applications"
  cd "$pkgname-$pkgver"
  install -Dm755 ivaldi -t "$pkgdir/usr/bin"
  install -Dm644 web/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/ivaldimaps.svg"
  install -Dm644 THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 docs/images/* -t "$pkgdir/usr/share/doc/$pkgname/docs/images" # shown in the README
}
