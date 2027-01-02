# Maintainer: motherofmilk <iulian.dita@gmail.com>

pkgname=exposuremap-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Show how a Docker Compose change alters reachability and compromise blast radius'
arch=('x86_64' 'aarch64')
url='https://github.com/iuliandita/exposuremap'
license=('Apache-2.0')
provides=("exposuremap=${pkgver}")
conflicts=('exposuremap')
options=('!strip' '!debug')
source_x86_64=("exposuremap-${pkgver}-linux-amd64.tar.gz::${url}/releases/download/v${pkgver}/exposuremap-linux-amd64.tar.gz")
source_aarch64=("exposuremap-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/v${pkgver}/exposuremap-linux-arm64.tar.gz")
sha256sums_x86_64=('0d4df8976276624fc8ca2eb97029bde4ceaf858167eea6b7aa52b11b6e5958b9')
sha256sums_aarch64=('b3e43a726ccb0cb2f331db3eec0c266d85a0cc7be0010a81e5258353ae36b760')

package() {
  local goarch=amd64
  [[ "$CARCH" == aarch64 ]] && goarch=arm64
  cd "exposuremap-linux-${goarch}"
  install -Dm755 exposuremap "${pkgdir}/usr/bin/exposuremap"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
