pkgname=go-ios
pkgver=1.3.2
pkgrel=1
pkgdesc="Operating system independent implementation of iOS device features"
arch=('x86_64')
url="https://github.com/danielpaulus/go-ios"
license=('MIT')
depends=('glibc' 'usbmuxd')
makedepends=('go')
optdepends=('lldb: debug apps on a device')
conflicts=('go-ios-git' 'go-ios-bin')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ee5283359650cd7040f785d0eb8c6376b09bca3255cb20bcbfc4e8769f4a25bb')

build() {
  cd "go-ios-${pkgver}"
  sed -i "s/local-build/${pkgver}/" main.go
  go build -trimpath -buildmode=pie -mod=readonly -o go-ios .
}

package() {
  cd "go-ios-${pkgver}"
  install -Dm755 go-ios "${pkgdir}/usr/bin/go-ios"
  ln -s go-ios "${pkgdir}/usr/bin/ios"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
