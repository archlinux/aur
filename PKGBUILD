# Maintainer: Dmitriy Q atsip-help <at> yandex <dot> ru
pkgname=ommesh-bin
_pkgname=${pkgname^}
pkgver=0.15.1
pkgrel=1
pkgdesc="Chat over a MeshCore LoRa mesh through a radio on Bluetooth, USB or Wi-Fi."
arch=('x86_64' 'arm64')
url="https://ommesh.ru/#features"
license=('GPL3')
depends=("libayatana-appindicator" "webkit2gtk-4.1" "gtk3")
provides=("${_pkgname%-bin}")
conflicts=("${_pkgname%-bin}")
source=("https://github.com/cm4ker/${_pkgname%-bin}/releases/download/v${pkgver}/${_pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('6d5fc8520d60b357342fbef380f7f826825d8c4929ba4aebca86b0ce541ebd59')

package(){
	bsdtar xzf data.tar.gz -C "${pkgdir}"
        install -d "${pkgdir}/opt/${_pkgname%-bin}"
}
