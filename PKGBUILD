# Maintainer: ALi3naTEd0 <https://github.com/ALi3naTEd0>
# MiSalaTV built from its source. It has no TMDB key of its own (misalatv-bin
# does): the setup asks for yours. Written by packaging/aur/make.sh and sent
# to the AUR by the release workflow.
pkgname=misalatv
pkgver=0.1.0beta.11
pkgrel=1
pkgdesc="Your TV watch history, kept by itself: follows your TVs and sends what you watch to Trakt and Simkl"
arch=('x86_64' 'aarch64')
url="https://github.com/ALi3naTEd0/misalatv"
license=('MIT')
depends=('sh' 'hicolor-icon-theme')
makedepends=('go')
optdepends=('xdg-utils: open the dashboard from the app menu'
            'chromium: sign in to Netflix and Prime Video (or Chrome, Edge, Brave)')
options=('!debug')
install=misalatv.install
_ver=0.1.0-beta.11
source=("$url/releases/download/v${_ver}/misalatv_${_ver}_source.tar.gz")
sha256sums=('7848e2b3635d909bbf2e7528551e9bd3fa36d8fa6635fc39cc60230abed8d5ce')

prepare() {
  cd "misalatv_${_ver}_source/misalatv"
  export GOPATH="$srcdir/go" GOFLAGS=-modcacherw
  go mod download
}

build() {
  cd "misalatv_${_ver}_source/misalatv"
  export GOPATH="$srcdir/go" GOFLAGS="-trimpath -mod=readonly -modcacherw" CGO_ENABLED=0
  go build -ldflags "-s -w -X main.version=${_ver}" -o "$srcdir/misalatv-built" ./cmd/misalatv
}

check() {
  [ "$("$srcdir/misalatv-built" version)" = "misalatv ${_ver}" ]
}

package() {
  install -Dm755 misalatv-built "$pkgdir/usr/bin/misalatv"
  cd "misalatv_${_ver}_source"
  install -Dm755 packaging/linux/misalatv-open "$pkgdir/usr/bin/misalatv-open"
  install -Dm644 packaging/linux/misalatv.service "$pkgdir/usr/lib/systemd/user/misalatv.service"
  install -Dm644 packaging/linux/misalatv.desktop "$pkgdir/usr/share/applications/misalatv.desktop"
  install -Dm644 misalatv/web/public/icon-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/misalatv.png"
  install -Dm644 misalatv/web/public/favicon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/misalatv.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 misalatv/config.example.toml "$pkgdir/usr/share/doc/$pkgname/config.example.toml"
}
