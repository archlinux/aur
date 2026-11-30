# Maintainer: markusressel <mail+archlinuxaur@markusressel.de>
#
# This file is maintained in https://github.com/markusressel/xtouch-daemon/tree/main/packaging/aur/xtouch-daemon-gui-bin
# and published to the AUR with packaging/aur/publish.sh (see RELEASING.md). Don't edit it on the AUR directly.
pkgname=xtouch-daemon-gui-bin
_pkgname=xtouch-daemon-gui
pkgver=0.3.0
pkgrel=1
pkgdesc="The GUI of xtouch-daemon: edit the configuration of the X-Touch Extender, with a live view of the device"
arch=('any')
url="https://github.com/markusressel/xtouch-daemon"
license=('AGPL-3.0-or-later')
# the GUI runs on the system's Python with its PyQt6, and uses the packages of xtouch-daemon-bin, which has the code
# of the GUI too; not "=${pkgver}": an AUR helper installs xtouch-daemon-bin first, which must not break this package
depends=("xtouch-daemon-bin>=${pkgver}" 'python>=3.14' 'python<3.15' 'python-pyqt6' 'qt6-base' 'qt6-declarative')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
source=("${_pkgname}-${pkgver}-any.tar.gz::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-any.tar.gz")
sha256sums=('d4ad9fde4a455eaf4eccbef956ec9e2c2d682e23dc19e0429f2adaaf7441d138')

package() {
	cd "${srcdir}/${_pkgname}-${pkgver}-any"
	# not -a: the files belong to root in the package, not to the user who built it
	cp -dr --preserve=mode,timestamps usr "${pkgdir}/"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
