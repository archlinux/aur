# Maintainer: Frédéric Lachapelle <frederic.lachapelle7@gmail.com>

pkgname=open-tv-bin
pkgver=1.9.2
pkgrel=1
pkgdesc='Fast and powerful IPTV app'
arch=('x86_64')
url='https://github.com/fredolx/open-tv'
license=('GPL2')
depends=(
        'mpv'
        'yt-dlp'
        'webkit2gtk-4.1'
        'ffmpeg'
        )
options=(
    !emptydirs
)
source=(
  "https://github.com/Fredolx/open-tv/releases/download/v${pkgver}/Fred.TV_${pkgver}_amd64.deb"
)
sha512sums=('0c238b52eeb5813b928f35be7b4aaf939316de0e990408c5f2ed7c8384b0a74cdb493293555aaa15fb9ca6114c36301ee0f364f38c2cb7737a06800a220562b3')

prepare() {
    bsdtar -xf "${srcdir}/data.tar.gz" -C "${srcdir}/"
}

package() {
    cp -a \
        "${srcdir}/usr/" \
        "${pkgdir}/usr/"
}
