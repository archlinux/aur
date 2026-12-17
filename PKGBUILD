# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=isi_music-bin
pkgver=3.0.0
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
sha256sums_x86_64=('e450d8569ed27839282ca9cef4767d64d0784dffcba48b1f98ad77b430c8f648')
sha256sums_aarch64=('f09e009bafb8737d5ac9f2b0b05ad4d666fb4846efceeadbf22dc9867941048f')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/isi-music"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
