# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nexus-code-bin
pkgver=1.4.1
pkgrel=1
pkgdesc="AI coding agent that lets you review single edits and steer it as it works"
arch=('x86_64' 'aarch64')
url="https://github.com/mikeholownych/nexus-code"
license=('MIT' 'Apache-2.0')
depends=('git' 'glibc' 'libgcc' 'libstdc++' 'nodejs>=22' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nexus-linux-x86_64-v${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nexus-code-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('c1e54309974a10f745d14b6d2b3ea72565ef2204361d10cce3342c0319d2c498')
sha256sums_aarch64=('272812f062b1c0ef031bdf3ec7da735f75158d151149ea1d3367ebcc97752863')

package() {
  cd "nexus"
  install -dm755 "${pkgdir}/usr/lib/${pkgname%-bin}" "${pkgdir}/usr/bin"
  cp -a --no-preserve=ownership bin eval lib VERSION compatibility.json MANIFEST.sha256 "${pkgdir}/usr/lib/${pkgname%-bin}/"
  ln -s "/usr/lib/${pkgname%-bin}/bin/nexus" "${pkgdir}/usr/bin/nexus"
  install -Dm644 LICENSE LICENSE-APACHE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  # Missing from the aarch64 archive
  if [[ -f THIRD_PARTY_NOTICES.txt ]]; then
    install -Dm644 THIRD_PARTY_NOTICES.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
  fi
}
