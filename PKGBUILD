# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-rsk-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Security gate that blocks the build until vulnerabilities in AI-generated code are fixed"
arch=('x86_64' 'aarch64')
url="https://github.com/krigsexe/ai-rsk"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/krigsexe/ai-rsk/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ai-rsk-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ai-rsk-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('477b7ac47836036dca0290db55a0cc49a74d54203c7c64f631a2eea124443df3')
sha256sums_x86_64=('1d088568983348c579ceacadcec7a843a23d88df1a1adbb8040929e59dfcb6f7')
sha256sums_aarch64=('533f1595764c9dce4b308416dcc295518ab84e2c2833514cc68679dd20c2a3b8')

package() {
  install -Dm755 "ai-rsk" "${pkgdir}/usr/bin/ai-rsk"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
