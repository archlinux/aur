# Maintainer: Dmitriy Q atsip-help <at> yandex <dot> ru
pkgname=ommesh-bin
_pkgname=${pkgname^}
pkgver=0.13.0
pkgrel=5
pkgdesc="Chat over a MeshCore LoRa mesh through a radio on Bluetooth, USB or Wi-Fi."
arch=('x86_64' 'arm64')
url="https://ommesh.ru/#features"
license=('GPL3')
depends=("libayatana-appindicator" "webkit2gtk-4.1" "gtk3")
provides=("${_pkgname%-bin}")
conflicts=("${_pkgname%-bin}")
source=("https://github.com/cm4ker/${_pkgname%-bin}/releases/download/v${pkgver}/${_pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('68004ae7bd4c982ba7306ff0616f7b544321ce71405d1b594856934778704dee')

package(){
	bsdtar xzf data.tar.gz -C "${pkgdir}"
        install -d "${pkgdir}/opt/${_pkgname%-bin}"
}
