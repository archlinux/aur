# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-kubediff

pkgname=kubediff
pkgver=0.6.0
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
sha256sums=('d44332554d8059c86b9bd69c498bccb7d7a554f5c5450c0c37b4408210ac3695')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/kubediff-${pkgver}" "${pkgdir}/usr/bin/kubediff"
    install -Dm644 "/dev/null" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
