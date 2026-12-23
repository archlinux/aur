pkgname=goanime
pkgver=2.0.7
pkgrel=1
pkgdesc="Search, stream and download anime, movies and TV shows from the terminal"
arch=('x86_64')
url="https://github.com/alvarorichard/GoAnime"
license=('MIT')
depends=('mpv')
optdepends=('ffmpeg: embed subtitles in downloads and upscale videos'
            'discord: Discord Rich Presence')
source=("${pkgname}-${pkgver}::https://github.com/alvarorichard/GoAnime/releases/download/v${pkgver}/goanime-linux-amd64")
sha256sums=('74a94e67b34be8400693c7a7a9852280a5f43b3a0af79023670cc1cc9bb5f662')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/goanime"
}
