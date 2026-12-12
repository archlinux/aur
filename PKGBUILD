# Maintainer: Andrew Simmons <agsimmons0 at gmail dot com>
# Contributor:: Tab Fitts <tfitts [at] spryservers [dot] net>

pkgname=splashtop-business
pkgver=3.8.6.0
pkgrel=1
# The client links libxdo.so.3, but Arch's xdotool now ships libxdo.so.4.
# Build the v3 library from upstream source and keep it private to the app.
_xdover=3.20211022.1
pkgdesc="Splashtop Business. Remotely access your desktop from any device from anywhere!"
arch=('x86_64')
url="https://www.splashtop.com/business"
license=('LicenseRef-Proprietary' 'BSD-3-Clause')
depends=('ffmpeg' 'gcc-libs' 'glibc' 'keyutils' 'libcap' 'libpulse' 'libx11' 'libxcb' 'libxinerama'
         'libxkbcommon' 'libxtst' 'qt5-base' 'systemd-libs' 'util-linux-libs' 'xcb-util-keysyms'
         'xcb-util' 'zlib')
makedepends=('patchelf')
optdepends=('bash-completion: Bash completion support'
            'curl: helper downloads'
            'evince: printing remote documents'
            'xdotool: printing remote documents')
provides=('splashtop-business')
options=('!strip')
install=${pkgname}.install
source=("https://download.splashtop.com/linuxclient/${pkgname}_Ubuntu_v${pkgver}_amd64.tar.gz"
        "xdotool-${_xdover}.tar.gz::https://github.com/jordansissel/xdotool/releases/download/v${_xdover}/xdotool-${_xdover}.tar.gz")
sha256sums=('1f83c2dc7d9151cbca3f3f70fdff391121e9b5e3f6ef46d0a6d662b7c933a5da'
            '96f0facfde6d78eacad35b91b0f46fecd0b35e474c03e00e30da3fdd345f9ada')

prepare(){
    ar x splashtop-business_Ubuntu_amd64.deb
}

build(){
    make -C "xdotool-${_xdover}" WITHOUT_RPATH_FIX=1 libxdo.so.3
}

package(){
	# Extract package data
	tar xf data.tar.xz -C "${pkgdir}"

    # Disable SRUsb.service until it's clear what it's purpose is
    # Move unit file to correct location
    # mkdir -p "$pkgdir/usr/lib/systemd/system/"
    # mv "$pkgdir/etc/systemd/system/SRUsb.service" "$pkgdir/usr/lib/systemd/system/"
    rm -r "$pkgdir/etc/"

    mkdir -m 777 "$pkgdir/opt/splashtop-business/config"
    mkdir -m 755 "$pkgdir/opt/splashtop-business/dump"
    mkdir -m 777 "$pkgdir/opt/splashtop-business/log"

    # Private libxdo.so.3, found via RUNPATH
    install -Dm755 "xdotool-${_xdover}/libxdo.so.3" "$pkgdir/opt/splashtop-business/lib/libxdo.so.3"
    strip --strip-unneeded "$pkgdir/opt/splashtop-business/lib/libxdo.so.3"
    install -Dm644 "xdotool-${_xdover}/COPYRIGHT" "$pkgdir/usr/share/licenses/$pkgname/xdotool-COPYRIGHT"
    patchelf --set-rpath '$ORIGIN/lib' "$pkgdir/opt/splashtop-business/splashtop-business"
}
