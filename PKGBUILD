# Maintainer: Your Name <you@example.com>
# Upstream: https://github.com/mrtoadie/go-kubecontext-switcher

pkgname=kubecontext
pkgver=0.1.0
pkgrel=1
pkgdesc='Interactive Kubernetes context switcher built with Charm huh (binary release)'
arch=('x86_64')
url='https://github.com/mrtoadie/go-kubecontext-switcher'
license=('MIT')
depends=('glibc')
provides=('kubecontext' 'go-kubecontext-switcher')
conflicts=('go-kubecontext-switcher')
options=('!strip' '!debug')
# The release binary is UPX-packed; stripping would corrupt it.
source=("$pkgname-$pkgver::${url}/releases/download/v${pkgver}/kubecontext-linux-amd64")
sha256sums=('dde19ac9cc1c8088afd1174ea591be3171403668d001a5c6e1470c98ab8a67c2')

package() {
    install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/$pkgname"
}
