# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-clustercheck

pkgname=clustercheck
pkgver=0.5.0
pkgrel=1
pkgdesc="Kubernetes production-readiness audit as a single static Go binary"
arch=('x86_64')
url="https://github.com/mrtoadie/go-clustercheck"
license=('MIT')
groups=('kube-tools')
keywords=('audit' 'cli' 'golang' 'homelab' 'kubernetes')
provides=('clustercheck')
conflicts=('clustercheck')
source=("clustercheck-${pkgver}::https://github.com/mrtoadie/go-clustercheck/releases/download/v${pkgver}/clustercheck-linux-amd64")
sha256sums=('6692be6e17e8a93a383e4ea290f6dd002311a5ad62366c3cd1e69b30849c9d36')
options=('!strip')

package() {
    install -Dm755 "${srcdir}/clustercheck-${pkgver}" "${pkgdir}/usr/bin/clustercheck"
}
