# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokenfold-bin
_pkgname=tokenfold
pkgver=0.7.0
pkgrel=1
pkgdesc="Private, provider-neutral context compression for LLMs"
arch=('x86_64' 'aarch64')
url="https://github.com/snchimata/tokenfold"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/snchimata/tokenfold/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tokenfold-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tokenfold-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('f0d493c00c18901453d70b0e3acb8cf0930243408114cf53dee16cc7b9680a31')
sha256sums_aarch64=('bce9709306fd809cb4615046a3484f0e055179323982e9933ab558d3e2b19538')

package() {
  install -Dm755 tokenfold tokenfold-proxy -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
