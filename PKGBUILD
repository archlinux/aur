pkgname=hyperledger-fabric-ca
pkgver=1.5.24
pkgrel=1
pkgdesc="Certificate Authority for Hyperledger Fabric"
arch=('x86_64')
url="https://github.com/hyperledger/fabric-ca"
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
conflicts=('hyperledger-fabric-ca-git' 'hyperledger-fabric-ca-bin')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('3fc456bb6670dc1ecbd2b2941128890a585085e3851b870a7c58d4a70e6220ef')

build() {
  cd "fabric-ca-${pkgver}"
  export GOFLAGS="-trimpath -buildmode=pie"
  make native BASE_VERSION="v${pkgver}"
}

package() {
  cd "fabric-ca-${pkgver}"
  install -Dm755 bin/fabric-ca-* -t "${pkgdir}/usr/bin/"
}
