# Maintainer: motherofmilk <iulian.dita@gmail.com>

pkgname=exposuremap-bin
pkgver=0.1.0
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
sha256sums_x86_64=('9ef0d22c18ce408750069ea9a447083571906c7b70dd00427fe5b63ebd614297')
sha256sums_aarch64=('8e41ae425475f1e3544644a537000630fffa1b5fe3ac761bfae575b4421e170f')

package() {
  local goarch=amd64
  [[ "$CARCH" == aarch64 ]] && goarch=arm64
  cd "exposuremap-linux-${goarch}"
  install -Dm755 exposuremap "${pkgdir}/usr/bin/exposuremap"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
