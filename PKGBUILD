# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=durable-actors-bin
pkgver=0.26.2
pkgrel=1
pkgdesc="Open-source alternative to Cloudflare Durable Objects"
arch=('x86_64' 'aarch64')
url="https://github.com/TerseAI/durable-actors"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/durable-actors-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/durable-actors-linux-arm64.tar.gz")
sha256sums_x86_64=('afd81faeb01815795f5569d319d5bee74abd75b74c9aee060f7390dfdaa1de20')
sha256sums_aarch64=('1b15b7f2ee5d2556ac174af5795f7a8e6195674c4e5cde68214eb3d4d538d4d6')

package() {
  install -Dm755 "durable-actors" "${pkgdir}/usr/bin/durable-actors"
  install -Dm644 "LICENSE.terse-litestream" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.terse-ltx" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
