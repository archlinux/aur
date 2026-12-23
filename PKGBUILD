pkgname=hyperledger-fabric-ca-git
pkgver=1.5.24.r0.g35ba964
pkgrel=1
pkgdesc="Certificate Authority for Hyperledger Fabric (git version)"
arch=('x86_64')
url="https://github.com/hyperledger/fabric-ca"
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=("hyperledger-fabric-ca=${pkgver}")
conflicts=('hyperledger-fabric-ca' 'hyperledger-fabric-ca-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd fabric-ca
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd fabric-ca
  export GOFLAGS="-trimpath -buildmode=pie"
  # Fabric CA parses the components before the first hyphen as integers.
  make native BASE_VERSION="v${pkgver/.r/-r}"
}

package() {
  cd fabric-ca
  install -Dm755 bin/fabric-ca-* -t "${pkgdir}/usr/bin/"
}
