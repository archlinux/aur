# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=isi_music-bin
pkgver=2.2.0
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
sha256sums_x86_64=('c70c3780ea46ba8a0eef92a35fd0747a6d0a5d73ecbdd3883adbdf2c20593471')
sha256sums_aarch64=('977ced5b545860a7d7689c62185b6210e3095f7222bd766a1673557c7a7e1c03')

package() {
  install -Dm755 "./isi-music" "${pkgdir}/usr/bin/isi-music"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
