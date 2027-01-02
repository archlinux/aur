# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kividb-bin
pkgver=1.3.3
pkgrel=1
pkgdesc="Multi-threaded Redis and Valkey compatible server with full-text and vector search"
arch=('x86_64' 'aarch64')
url="https://github.com/kividbio/kividb"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kividb-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kividb-linux-aarch64.tar.gz")
sha256sums_x86_64=('cd10703b5d95ea2e79f755dff222d01f9042bb169bf45bef2aee5eef2b1cba50')
sha256sums_aarch64=('eb026a6ffc92b47328bcc780629b299a51f7426d1fd051ad1b3e4800df031527')

package() {
  install -Dm755 "kividb/kividb" "${pkgdir}/usr/bin/kividb"
  install -Dm644 "kividb/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
