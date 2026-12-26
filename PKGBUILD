# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=json-repair-bin
pkgver=0.0.20
pkgrel=1
pkgdesc="Repair malformed JSON from LLMs"
arch=('x86_64' 'aarch64')
url="https://github.com/RealAlexandreAI/json-repair"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/jsonrepair_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/jsonrepair_Linux_arm64.tar.gz")
sha256sums_x86_64=('8d7f828d6da86340de712a47b84679ef2bf8d6c40ba79997671b5e28f837246c')
sha256sums_aarch64=('ccd94eb2b061464e6141ee46ce71df2e165dba209c4f405f2c0b380afac931b8')

package() {
  install -Dm755 "jsonrepair" "${pkgdir}/usr/bin/jsonrepair"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
