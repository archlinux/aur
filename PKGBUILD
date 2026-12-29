# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-kubecontext-switcher

pkgname=kubecontext
pkgver=0.4.1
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
sha256sums=('37af01b4dfb1cb22131cb98ec70df0db8d3f8634b3fed21cc995e6ce73c48539')

package() {
    install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/$pkgname"
}
