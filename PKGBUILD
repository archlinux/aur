# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=durable-actors-bin
pkgver=0.22.1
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
sha256sums_x86_64=('31d3b03d9fd9c387ba5a74854a9bdfa5b063b4edacf49bae06c99d4a0cf7f961')
sha256sums_aarch64=('e531cfad6aaf3a069419ee87f1f948ac69c300bd0b1c81b2c6706df24f3a569e')

package() {
  install -Dm755 "durable-actors" "${pkgdir}/usr/bin/durable-actors"
  install -Dm644 "LICENSE.terse-litestream" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.terse-ltx" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
