# Maintainer: ALi3naTEd0 <https://github.com/ALi3naTEd0>
# MiSalaTV built from the latest commit, before it is released: for working
# on it and trying what comes next. Like misalatv, it has no TMDB key of its
# own: the setup asks for yours. It works out its own version, so this file
# only changes when the packaging does.
pkgname=misalatv-git
pkgver=0.1.0beta.9.r19.g5212a2c
pkgrel=1
pkgdesc="Your TV watch history, kept by itself: follows your TVs and sends what you watch to Trakt and Simkl (latest commit)"
arch=('x86_64' 'aarch64')
url="https://github.com/ALi3naTEd0/misalatv"
license=('MIT')
depends=('sh' 'hicolor-icon-theme')
makedepends=('git' 'go')
optdepends=('xdg-utils: open the dashboard from the app menu'
            'chromium: sign in to Netflix and Prime Video (or Chrome, Edge, Brave)')
provides=("misalatv=$pkgver")
conflicts=('misalatv')
options=('!debug')
install=misalatv.install
source=("misalatv::git+$url.git")
sha256sums=('SKIP')

# 0.1.0-beta.9-dev.17.g76c85e9 is 0.1.0beta.9.r17.g76c85e9 here: newer than
# beta 9, older than beta 10
pkgver() {
  misalatv/packaging/version.sh | sed -e 's/-dev\./.r/' -e 's/-//g'
}

prepare() {
  cd misalatv/misalatv
  export GOPATH="$srcdir/go" GOFLAGS=-modcacherw
  go mod download
}

build() {
  cd misalatv/misalatv
  export GOPATH="$srcdir/go" GOFLAGS="-trimpath -mod=readonly -modcacherw" CGO_ENABLED=0
  go build -ldflags "-s -w -X main.version=$(../packaging/version.sh)" -o "$srcdir/misalatv-built" ./cmd/misalatv
}

check() {
  [ "$("$srcdir/misalatv-built" version)" = "misalatv $(misalatv/packaging/version.sh)" ]
}

package() {
  install -Dm755 misalatv-built "$pkgdir/usr/bin/misalatv"
  cd misalatv
  install -Dm755 packaging/linux/misalatv-open "$pkgdir/usr/bin/misalatv-open"
  install -Dm644 packaging/linux/misalatv.service "$pkgdir/usr/lib/systemd/user/misalatv.service"
  install -Dm644 packaging/linux/misalatv.desktop "$pkgdir/usr/share/applications/misalatv.desktop"
  install -Dm644 misalatv/web/public/icon-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/misalatv.png"
  install -Dm644 misalatv/web/public/favicon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/misalatv.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 misalatv/config.example.toml "$pkgdir/usr/share/doc/$pkgname/config.example.toml"
}
