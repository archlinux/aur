# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=git-ai-bin
pkgver=1.7.7
pkgrel=1
pkgdesc="Git extension for tracking AI-generated code in your repositories"
arch=('x86_64' 'aarch64')
url="https://github.com/git-ai-project/git-ai"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/git-ai-project/git-ai/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/git-ai-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/git-ai-linux-arm64")
sha256sums=('8b630f843b98bfd63133e8b196c85cee003af873c2f70219c662c09afcbbfa84')
sha256sums_x86_64=('d24b14e6b4cb255e979c3017464bdcc442caf9e61d8eec4085ba7850999c0707')
sha256sums_aarch64=('7e33831830e6abdf5f05d02d38ae98faec990ab4d93b7f60dd96c764d0b20514')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/git-ai"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
