# Maintainer: MattiaPun <mattia@punjwani.pm>

pkgname=mxtui-git
_pkgname=MxTUI
pkgver=0.1.0.r0.ge77a853
pkgrel=1
pkgdesc="Lightweight, keyboard-first Matrix client for the terminal"
arch=('x86_64' 'aarch64')
url="https://git.punjwani.pm/Mattia/MxTUI"
license=('MIT')
makedepends=('go>=2:1.27' 'git')
optdepends=('libnotify: desktop notifications'
            'xdg-utils: open links and files'
            'wl-clipboard: copy text and paste pictures on Wayland'
            'xclip: copy text and paste pictures on X11')
provides=('mxtui')
conflicts=('mxtui')
options=('!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"
  export CGO_ENABLED=0
  go build -tags goolm -trimpath -mod=readonly -modcacherw \
    -ldflags "-s -w -X main.version=$pkgver -X main.commit=$(git rev-parse --short HEAD)" \
    -o mxtui .
}

check() {
  cd "$_pkgname"
  CGO_ENABLED=0 go test -tags goolm ./...
}

package() {
  cd "$_pkgname"
  install -Dm755 mxtui "$pkgdir/usr/bin/mxtui"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
