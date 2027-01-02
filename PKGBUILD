pkgname=goanime
pkgver=2.0.8
pkgrel=1
pkgdesc="Search, stream and download anime, movies and TV shows from the terminal"
arch=('x86_64')
url="https://github.com/alvarorichard/GoAnime"
license=('MIT')
depends=('mpv')
optdepends=('ffmpeg: embed subtitles in downloads and upscale videos'
            'discord: Discord Rich Presence')
source=("${pkgname}-${pkgver}::https://github.com/alvarorichard/GoAnime/releases/download/v${pkgver}/goanime-linux-amd64")
sha256sums=('3e8da07cfe3f04eb57e82560bf6e3e64e035702b7f770bf5097daf9126f16ad5')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/goanime"
}
