# Maintainer: William Tang <ttc0419@outlook.com>

pkgname=bricscad-cn
pkgver=27.1.06
pkgrel=1
pkgdesc="CAD Software for People Who Build the Future (Simplified Chinese)"
arch=('x86_64')
url='https://www.bricsys.com/'
license=('custom')

provides=('bricscad')
conflicts=('bricscad')
depends=('alsa-lib' 'glu' 'gtk3' 'libatomic' 'libgomp' 'libsecret' 'libsm' 'libxcrypt-compat' 'libxkbcommon-x11' 'libxkbfile' 'nss' 'openssl-3' 'xcb-util-cursor' 'xcb-util-keysyms' 'xcb-util-wm')
optdepends=('bricscad-communicator>=27: Addtional import/export file format support')

DLAGENTS+=('manual::/usr/bin/echo \ \ Note: Please download the package manually from the official website')
source=("manual://BricsCAD-V${pkgver}-1-x64-zh_CN.deb")
sha256sums=('8e554d2b5fcb1a086ac9c87ba2d695e02bc14079646f70f1869dbfd1a606c8e4')

options=(!strip)
install='bricscad-cn.install'

prepare() {
	tar -xpf data.tar.zst

	find . -type d -exec chmod 755 {} +

	mkdir var/bricsys/{Components,RenderMaterials/UserMaterials}
	chmod -R 777 var/bricsys/
}

package() {
	mv opt usr var $pkgdir/
}
