# Maintainer: Nocifer <apmichalopoulos at gmail dot com>
pkgname=kawaii-player
_pkgname=kawaii_player
pkgver=9.0.0
pkgrel=1
_pkgrel=1
pkgdesc="Multimedia player, media library manager and portable media server with PC-to-PC casting feature"
arch=(any)
url="https://github.com/kanishka-linux/kawaii-player"
license=('GPL3')
depends=('mpv' 'sqlite' 'python>=3.5' 'python-pyqt6' 'socat' 'qt6-webengine' 'curl' 'mplayer' 'ffmpegthumbnailer'
         'python-beautifulsoup4' 'python-dbus' 'python-lxml' 'python-mutagen' 'python-opengl' 'python-pillow'
		 'python-pyqt6-webengine' 'wget' 'python-setuptools' 'libnotify' 'python-pytaglib' 'python-mutagen')
optdepends=('python-pympv: modern opengl-render API for libmpv'
			'mpv: MPV media player'
            'libtorrent-rasterbar: torrent streaming'
            'youtube-dl: YouTube streaming'
            'xorg-server-xvfb: run in headless mode'
			'python-dbus: MPRIS D-Bus support'
			'openssl: SSL/TLS support'
			'ffmpeg: extracting and converting subtitles'
			'python-vlc: VLC media player'
			'vlc: VLC media player')
makedepends=('git' 'cython' 'python')
conflicts=('kawaii-player-git')
install=$pkgname.install
source=("https://github.com/kanishka-linux/${pkgname}/archive/refs/tags/v${pkgver}-${_pkgrel}.tar.gz")
sha256sums=('67d6a4fe0d33e662b22f0980cc0de92be84be7b2cca6a96f3c7ee31129061d94')

build() {
    cd ${srcdir}/${pkgname}-${pkgver}-${_pkgrel}
    python setup.py build
}

package() {
    cd ${srcdir}/${pkgname}-${pkgver}-${_pkgrel}

    python setup.py install --root="${pkgdir}" --optimize=1

    install -dm755 "${pkgdir}/usr/share/applications/"
    install -dm755 "${pkgdir}/usr/share/pixmaps/"

    cat "${srcdir}/${pkgname}-${pkgver}-${_pkgrel}/${_pkgname}/resources/${pkgname}.desktop" | sed "s/Kawaii-Player/Kawaii Player/g" | sed "s/kawaii-player\/resources\/tray/pixmaps\/${pkgname}/g" | sed "s/Exec=/Exec=${pkgname}/g" > "${pkgdir}/usr/share/applications/${pkgname}.desktop"

    cp "${srcdir}/${pkgname}-${pkgver}-${_pkgrel}/${_pkgname}/resources/tray.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
}
