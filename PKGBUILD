# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor:  Dimitris Kiziridis <ragouel at outlook dot com>
pkgname=werckmeister-bin
pkgver=1.4.7
pkgrel=1
pkgdesc="An open source Sheet Music MIDI Compiler."
arch=('x86_64')
url="http://werckme.github.io"
_ghurl="https://github.com/werckme/werckmeister"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'alsa-lib'
	'libgcc'
	'libstdc++'
)
options=(
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.sh::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-Linux.sh"
)
sha256sums=('e66a6f293d31abe83c9483b0a100fc4c974596d9c9cebdc3348e18898efcf5b4')
package () {
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}.sh"
	install -Dm755 -d "${pkgdir}/usr"
	"${srcdir}/${pkgname%-bin}-${pkgver}.sh" --prefix="${pkgdir}/usr" --skip-license
	chown root:root -R "${pkgdir}"
}