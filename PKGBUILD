pkgname=hyperledger-fabric2
pkgver=2.5.17
pkgrel=1
pkgdesc="Enterprise-grade permissioned distributed ledger framework"
arch=('x86_64')
url="https://github.com/hyperledger/fabric"
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
optdepends=('docker: run chaincode in containers'
            'go: package Go chaincode')
provides=("hyperledger-fabric=${pkgver}")
conflicts=('hyperledger-fabric' 'hyperledger-fabric-git' 'hyperledger-fabric-bin' 'hyperledger-fabric2-git' 'hyperledger-fabric2-bin')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2864e49ef404a418415e5b67d298bcea73ec779438f5b93c6439750e7f9fc0ce')

build() {
  cd "fabric-${pkgver}"
  export GOFLAGS="-trimpath -buildmode=pie"
  make native FABRIC_VER="${pkgver}" EXTRA_VERSION=release
}

package() {
  cd "fabric-${pkgver}"
  install -Dm755 build/bin/* -t "${pkgdir}/usr/bin/"
}
