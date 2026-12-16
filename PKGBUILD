# Maintainer Chris Werner Rau <aur@cwrau.io>

_binname=kubectl-node_shell
pkgname=${_binname/_/-}
pkgver=1.12.0 # renovate: datasource=github-releases depName=kvaps/kubectl-node-shell
pkgrel=1
pkgdesc="Exec into node via kubectl"
url="https://github.com/kvaps/$pkgname"
license=('Apache-2.0')
arch=('x86_64')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz" "k9s-node-shell.yaml")
optdepends=(
  'k9s: to use the included k9s plugin'
)
sha512sums=('c37b80e580108dfaa049fad400194e1600a92131ef6af28d4ddb08e18e447625cd2f0b1ec1735cc7dd586f8c25b1156daece174c7ada4e25161d59e85167ac96'
            '68be04c97ce66c172836cefb3bb1a2ea23cb0e246164f15bfc3d1b5d9dad4542f13e851aeff1100d93572202973f601eb2c081da7754f42f8ff8fc3cb354940a')

package() {
  install -D -m 0755 "$srcdir/$pkgname-$pkgver/$_binname" "$pkgdir/usr/bin/$_binname"
  install -D -m 0755 "$srcdir/k9s-node-shell.yaml" "$pkgdir/usr/share/k9s/plugins/node-shell.yaml"
}

#vim: syntax=sh
