# Maintainer: Sick Codes <info at sick dot codes>
# Maintainer: Christian Hoff <https://github.com/choff>
# Contributor: Tobias Martin <tm-x at gmx dot net>

_commit=ecbdfe64c72a38cd775aa151aae3301bdb69e741

pkgname=binder_linux-dkms
pkgver=7.2
pkgrel=1
arch=("any")
url='https://github.com/choff/anbox-modules'
pkgdesc='Android kernel driver fork by @choff in DKMS format, binder only.'
license=("GPL-2.0-only")
provides=(BINDER-MODULE)
conflicts=("anbox-modules-dkms")
source=("anbox-modules-${_commit}.tar.gz::https://github.com/choff/anbox-modules/archive/${_commit}.tar.gz")
sha256sums=('722b40df2ad1c2d1597f20ad110edfb20321aeff934e2a21e12abd2afc949aef')
prepare(){
    cd "${srcdir}/anbox-modules-${_commit}"
    find "${srcdir}" -mindepth 1 -maxdepth 1 -type l \( -name "*.patch" -o -name "*.diff" \) \
        -printf "Applying %f...\n" \
        -exec patch -Np1 -i {} \;
}
package(){
    depends=('dkms')
    install -Dm644 -t "${pkgdir}/usr/src/binder-1" \
        "${srcdir}/anbox-modules-${_commit}/binder/"*.{c,h} \
        "${srcdir}/anbox-modules-${_commit}/binder/dkms.conf" \
        "${srcdir}/anbox-modules-${_commit}/binder/Makefile"
}
