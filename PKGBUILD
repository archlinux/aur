_pkgname="opentrack-launcher"
pkgname="${_pkgname}-git"
pkgdesc="A script to launch the Windows version of opentrack along with a steam game/app in the same prefix and with the same proton version."
pkgver=r24.1204501
pkgrel=1
arch=('x86_64')
url="https://github.com/markx86/${_pkgname}"
provides=("opentrack-launcher")
license=('GPL3')
depends=("p7zip" "python")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/${_pkgname}"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
	cd "${srcdir}/${_pkgname}"
	install -Dm755 opentrack-launcher "${pkgdir}/usr/bin/opentrack-launcher"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licences/${pkgname}/LICENSE"
}
