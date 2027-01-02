# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=isi_music-bin
pkgver=3.0.1
pkgrel=1
pkgdesc="Terminal music player with Spotify streaming and local files"
arch=('x86_64' 'aarch64')
url="https://github.com/glrmrissi/isi_music"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libpulse')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/glrmrissi/isi_music/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/isi-music-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/isi-music-linux-arm64")
sha256sums=('cb09d994546e8d025928dd9e69b93be30446d7c26e0d6ac00abe9c2d965d004b')
sha256sums_x86_64=('93980d626a354e0f991fb5b2e80270718acf789b53d690e671b57f3c313ea5bf')
sha256sums_aarch64=('d655508141acab3152f57f1de544afe2d2dffab0fff4461eff5248d9b995a993')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/isi-music"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
