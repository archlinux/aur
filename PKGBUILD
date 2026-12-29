# Maintainer: Mizzt <mizztgc@gmail.com>
pkgname=konaste-linux
pkgver='0.3'
pkgrel=1
epoch=
pkgdesc="Run KONAMI Amusement Game Station (Konaste) games using Wine"
arch=('x86_64')
url="https://github.com/mizztgc/konaste-linux"
license=('GPL')
groups=()
depends=( 'bash' 'wine>=9.0' 'wine-mono>=8.1.0' 'noto-fonts-cjk'
		  'pipewire-pulse' 'wget' 'xdg-utils' 'hicolor-icon-theme'
		  'gstreamer' 'gst-plugins-ugly' 'gst-libav' 'x264' 'ffmpeg' 'zenity' )
makedepends=()
checkdepends=()
optdepends=(
	"msitools: for silent install (--silent)"
	)
provides=()
conflicts=()
replaces=()
backup=()
options=()
install="$pkgname.install"
changelog=
source=("https://github.com/mizztgc/${pkgname}/releases/download/v${pkgver}/konaste-linux-v${pkgver}.tar.gz")
#source=("konaste-linux-v${pkgver}.tar.gz")
noextract=()
sha256sums=('b9340686aad1fc8ebba4b1449dd7847d0baebdbcbb6ac3e3da6971507173ee77')
validpgpkeys=()

package() {
	cd "${srcdir}"/"${pkgname}"
	./install.sh --prefix "${pkgdir}/usr" -P
}
