# Maintainer: Ruben Gees <rubengees7@gmail.com>

pkgname=video-converter-daemon-bin
pkgver=0.0.5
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
sha256sums=("40117ce7c06b5435cc5cfbe595f92c2769d01275d3b509bc25115902e9143e37")

package() {
    install -Dm755 video-converter-daemon -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
    install -Dm644 video-converter-daemon.service \
        "$pkgdir/usr/lib/systemd/user/video-converter-daemon.service"
}
