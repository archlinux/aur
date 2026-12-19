# Maintainer: mrtoadie <mrtoadie at github>
pkgname=kubediff
pkgver=0.4.1
pkgrel=1
pkgdesc="Capture Kubernetes resource snapshots and diff them - see what changed in your cluster"
arch=('x86_64')
url="https://github.com/mrtoadie/go-kubediff"
license=('MIT')
provides=('kubediff')
conflicts=('kubediff')
source=("kubediff-${pkgver}::https://github.com/mrtoadie/go-kubediff/releases/download/v${pkgver}/kubediff-linux-amd64")
sha256sums=('98314c3325bae5c3333d8cd6dfa8bb2bb0ac917b86cf5aac9fbc3e50cdce60ae')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/kubediff-${pkgver}" "${pkgdir}/usr/bin/kubediff"
    install -Dm644 "/dev/null" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
