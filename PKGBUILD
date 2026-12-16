# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.79.0 # renovate: datasource=github-releases depName=giantswarm/muster
pkgrel=1
pkgdesc="MCP tool management and workflow proxy"
url="https://github.com/giantswarm/$_pkgname"
license=('Apache-2.0')
arch=('x86_64' 'aarch64')
provides=("$_pkgname")
conflicts=("$_pkgname" "${_pkgname}-git")
source_x86_64=(
  "$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/${_pkgname}-linux-amd64"
)
source_aarch64=(
  "$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/${_pkgname}-linux-arm64"
)
sha512sums_x86_64=('1f409ef9b89245c121f14d2d7ae2d57fe11f7545824a5bd62d20d8dec4d68bda3c4b845671ea32fc05b27ca8c3324a2e84647e882c2e08b5e32410d6a0e0ef0c')
sha512sums_aarch64=('208ada33f48f1123110016dd8ccc2146082f00d1476873cc6ff187c2a5edf01825de85b2b465fadca4bb209ae6646ed6b5eac8d8f9db0ee2b7fe35d11ba952eb')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
