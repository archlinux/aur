# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=durable-actors-bin
pkgver=0.22.0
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
sha256sums_x86_64=('87d9c1a17664981577d975baaba163a89e9643a6603561f91b14e69bc3ffc08e')
sha256sums_aarch64=('c0b5a1177a298e80359901a91b4c3725e894004c6fbd6c8a0692a82f2c95654b')

package() {
  install -Dm755 "durable-actors" "${pkgdir}/usr/bin/durable-actors"
  install -Dm644 "LICENSE.terse-litestream" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.terse-ltx" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
