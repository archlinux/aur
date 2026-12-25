# Maintainer: Ruben Gees <rubengees7@gmail.com>

pkgname=video-converter-daemon-bin
pkgver=0.0.3
pkgrel=1
pkgdesc="Watch a folder and convert new videos to AV1"
url="https://github.com/rubengees/video-converter-daemon"
license=("MIT")
arch=("x86_64")
depends=("ffmpeg")
provides=("video-converter-daemon")
conflicts=("video-converter-daemon")
install=video-converter-daemon.install
source=("https://github.com/rubengees/video-converter-daemon/releases/download/$pkgver/video-converter-daemon-$pkgver-x86_64.tar.gz")
sha256sums=("79841d0a5be94394d12858156fb639c34885072a61028fdc15c162664fa1a4b8")

package() {
    install -Dm755 video-converter-daemon -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
    install -Dm644 video-converter-daemon.service \
        "$pkgdir/usr/lib/systemd/user/video-converter-daemon.service"
}
