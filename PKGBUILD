# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-kubediff

pkgname=kubediff
pkgver=0.6.2
pkgrel=1
pkgdesc="Capture Kubernetes resource snapshots and diff them - see what changed in your cluster"
arch=('x86_64')
url="https://github.com/mrtoadie/go-kubediff"
license=('MIT')
groups=('kube-tools')
keywords=('cli' 'diff' 'golang' 'kubernetes' 'snapshot')
provides=('kubediff')
conflicts=('kubediff')
source=("kubediff-${pkgver}::https://github.com/mrtoadie/go-kubediff/releases/download/v${pkgver}/kubediff-linux-amd64")
sha256sums=('6d5e9030455f81cf718e069eb4c058e161c57a026ed8f9f2c83a04a22b13fa47')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/kubediff-${pkgver}" "${pkgdir}/usr/bin/kubediff"
    install -Dm644 "/dev/null" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
