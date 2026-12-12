# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=isi_music-bin
pkgver=2.3.1
pkgrel=1
pkgdesc="Terminal music player with Spotify streaming and local files"
arch=('x86_64' 'aarch64')
url="https://github.com/glrmrissi/isi_music"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/glrmrissi/isi_music/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/isi-music-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/isi-music-linux-arm64.tar.gz")
sha256sums=('cb09d994546e8d025928dd9e69b93be30446d7c26e0d6ac00abe9c2d965d004b')
sha256sums_x86_64=('b7b35b0680b348b5cbd8fefaba1bf9127b0f0e5278c0dc4f68674e44560e11cb')
sha256sums_aarch64=('b0e1aa8303e915d5b4c6709a64226de5cbff76031ded44e8fc1b05ea8be62fa9')

package() {
  install -Dm755 "./isi-music" "${pkgdir}/usr/bin/isi-music"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
