# Maintainer: Dmitriy Q atsip-help <at> yandex <dot> ru
pkgname=Ommesh-bin
pkgver=0.13.0
pkgrel=4
pkgdesc="Chat over a MeshCore LoRa mesh through a radio on Bluetooth, USB or Wi-Fi."
arch=('x86_64' 'arm64')
url="https://ommesh.ru/#features"
license=('GPL3')
depends=("libayatana-appindicator" "webkit2gtk-4.1" "gtk3")
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
source=("https://github.com/cm4ker/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('68004ae7bd4c982ba7306ff0616f7b544321ce71405d1b594856934778704dee')

package(){
	bsdtar xzf data.tar.gz -C "${pkgdir}"
        install -d "${pkgdir}/opt/${pkgname%-bin}"
}
