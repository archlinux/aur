# Maintainer: William Tang <ttc0419@outlook.com>

pkgname=bricscad
pkgver=27.1.07
pkgrel=1
pkgdesc="CAD Software for People Who Build the Future"
arch=('x86_64')
url='https://www.bricsys.com/'
license=('custom')

conflicts=('bricscad-cn')
depends=('alsa-lib' 'glu' 'gtk3' 'libatomic' 'libgomp' 'libsecret' 'libsm' 'libxcrypt-compat' 'libxkbcommon-x11' 'libxkbfile' 'nss' 'openssl-3' 'xcb-util-cursor' 'xcb-util-keysyms' 'xcb-util-wm')
optdepends=('bricscad-communicator>=27: Addtional import/export file format support')

DLAGENTS+=('manual::/usr/bin/echo \ \ Note: Please download the package manually from the official website')
source=("manual://BricsCAD-V${pkgver}-1-x64-en_US.deb")
sha256sums=('b9a4ad216e01fffaf047ceccb3554d7b7b8598014399b7f6ecd2a7327a94333e')

options=(!strip)
install='bricscad.install'

prepare() {
    tar -xpf data.tar.zst

    find . -type d -exec chmod 755 {} +

    mkdir var/bricsys/{Components,RenderMaterials/UserMaterials}
    chmod -R 777 var/bricsys/
}

package() {
    mv opt usr var $pkgdir/
}
