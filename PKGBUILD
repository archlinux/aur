# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-kubecontext-switcher

pkgname=kubecontext
pkgver=0.3.0
pkgrel=1
pkgdesc='Interactive Kubernetes context switcher built with Charm huh (binary release)'
arch=('x86_64')
url='https://github.com/mrtoadie/go-kubecontext-switcher'
license=('MIT')
groups=('kube-tools')
keywords=('context' 'kubeconfig' 'kubectl' 'kubernetes')
depends=('glibc')
provides=('kubecontext' 'go-kubecontext-switcher')
conflicts=('go-kubecontext-switcher')
options=('!strip' '!debug')
# The release binary is UPX-packed; stripping would corrupt it.
source=("$pkgname-$pkgver::${url}/releases/download/v${pkgver}/kubecontext-linux-amd64")
sha256sums=('7f63cba374c96805a608e3b043f2390e8678d5b3886de7890ea4b34716a90c61')

package() {
    install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/$pkgname"
}
