pkgname=set-rgb-full
pkgver=1.0.0
pkgrel=1
pkgdesc="Workaround for Linux 7.3 display contrast regression on AMDGPU"
arch=('any')
license=('0BSD')
depends=('python' 'libdrm')
source=('set-rgb-full' 'set-rgb-full.service')
install=messag.install
pre_install=messag.install
b2sums=('SKIP' 'SKIP')
options=(!debug)

package() {
    install -Dm0755 -t "${pkgdir}/usr/lib" "${srcdir}/set-rgb-full"
    install -Dm0644 -t "${pkgdir}/usr/lib/systemd/system" "${srcdir}/set-rgb-full.service"
}
