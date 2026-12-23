pkgname=hyperledger-fabric2-git
pkgver=2.5.17.r0.g432ca1e
pkgrel=1
pkgdesc="Enterprise-grade permissioned distributed ledger framework (git version)"
arch=('x86_64')
url="https://github.com/hyperledger/fabric"
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
optdepends=('docker: run chaincode in containers'
            'go: package Go chaincode')
provides=("hyperledger-fabric=${pkgver}" "hyperledger-fabric2=${pkgver}")
conflicts=('hyperledger-fabric' 'hyperledger-fabric-git' 'hyperledger-fabric-bin' 'hyperledger-fabric2' 'hyperledger-fabric2-bin')
source=("git+${url}.git#branch=release-2.5")
sha256sums=('SKIP')

pkgver() {
  cd fabric
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd fabric
  export GOFLAGS="-trimpath -buildmode=pie"
  make native FABRIC_VER="${pkgver}" EXTRA_VERSION="${pkgver##*.g}"
}

package() {
  cd fabric
  install -Dm755 build/bin/* -t "${pkgdir}/usr/bin/"
}
