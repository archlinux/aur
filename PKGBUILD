pkgname=roplayer
pkgver=1.3.3
pkgrel=1
pkgdesc="RoPlayer - a desktop music player for Linux built with PyQt6"
arch=('any')
url="https://github.com/rohanisawesome/RoPlayer"
license=('MIT')
depends=('python' 'python-pyqt6' 'python-mutagen' 'python-pychromecast' 'python-dbus' 'python-gobject')
source=("$pkgname-$pkgver.tar.gz::https://github.com/rohanisawesome/RoPlayer/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8ee689162b96c677e254031073e9d25dc0a389b34604fa028d57d1278b4edece')

package() {
    cd "$srcdir"/RoPlayer-*

    install -d "${pkgdir}/usr/share/roplayer"
    install -d "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/share/applications"
    install -d "${pkgdir}/usr/share/pixmaps"

    install -m644 icon.png "${pkgdir}/usr/share/pixmaps/roplayer.png"

    cp player.py "${pkgdir}/usr/share/roplayer/"
    install -Dm644 -t "${pkgdir}/usr/share/roplayer/roplayer_app" roplayer_app/*.py
    # The RoPlayer DJ's voice clips (see roplayer_app/dj.py)
    cp -r dj_voice "${pkgdir}/usr/share/roplayer/"
    chmod -R u=rwX,go=rX "${pkgdir}/usr/share/roplayer/dj_voice"
    install -m755 roplayer "${pkgdir}/usr/bin/roplayer"

    install -m644 roplayer.desktop "${pkgdir}/usr/share/applications/roplayer.desktop"
}
