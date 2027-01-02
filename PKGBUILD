# Maintainer: motherofmilk <iulian.dita@gmail.com>

pkgname=exposuremap-bin
pkgver=0.2.1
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
sha256sums_x86_64=('be14c1c64bc2b3a9df92c774908fae644d37c708e84dd415d6b7876be07e4e12')
sha256sums_aarch64=('97b2f1b7ac9da9df5eb477cf5608ec9257b235d9f3f1951b88d354c4519b9462')

package() {
  local goarch=amd64
  [[ "$CARCH" == aarch64 ]] && goarch=arm64
  cd "exposuremap-linux-${goarch}"
  install -Dm755 exposuremap "${pkgdir}/usr/bin/exposuremap"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
