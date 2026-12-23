# Maintainer: mrtoadie <mrtoadie at github>
pkgname=kubediff
pkgver=0.5.0
pkgrel=1
pkgdesc="Capture Kubernetes resource snapshots and diff them - see what changed in your cluster"
arch=('x86_64')
url="https://github.com/mrtoadie/go-kubediff"
license=('MIT')
provides=('kubediff')
conflicts=('kubediff')
source=("kubediff-${pkgver}::https://github.com/mrtoadie/go-kubediff/releases/download/v${pkgver}/kubediff-linux-amd64")
sha256sums=('1cb1132f67a21526ce6409c8c422844deeeaf0b865bb7fbcaf640f12741993fa')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/kubediff-${pkgver}" "${pkgdir}/usr/bin/kubediff"
    install -Dm644 "/dev/null" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
