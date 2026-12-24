pkgname=go-ios-git
pkgver=1.3.2.r59.gabba4df
pkgrel=1
pkgdesc="Operating system independent implementation of iOS device features (git version)"
arch=('x86_64')
url="https://github.com/danielpaulus/go-ios"
license=('MIT')
depends=('glibc' 'usbmuxd')
makedepends=('git' 'go')
optdepends=('lldb: debug apps on a device')
provides=("go-ios=${pkgver}")
conflicts=('go-ios' 'go-ios-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd go-ios
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd "go-ios"
  sed -i "s/local-build/${pkgver}/" main.go
  go build -trimpath -buildmode=pie -mod=readonly -o go-ios .
}

package() {
  cd "go-ios"
  install -Dm755 go-ios "${pkgdir}/usr/bin/go-ios"
  ln -s go-ios "${pkgdir}/usr/bin/ios"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
