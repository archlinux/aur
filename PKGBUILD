# Maintainer: mrtoadie <mrtoadie at github>
pkgname=kubediff
pkgver=0.3.0
pkgrel=1
pkgdesc="Capture Kubernetes resource snapshots and diff them - see what changed in your cluster"
arch=('x86_64')
url="https://github.com/mrtoadie/go-kubediff"
license=('MIT')
provides=('kubediff')
conflicts=('kubediff')
source=("kubediff-${pkgver}::https://github.com/mrtoadie/go-kubediff/releases/download/v${pkgver}/kubediff-linux-amd64")
sha256sums=('62da0d44c1ab4b5ee2301f2ac81ce85f89c667a4b97cd62ec43c6221e1cee966')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/kubediff-${pkgver}" "${pkgdir}/usr/bin/kubediff"
    install -Dm644 "/dev/null" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
