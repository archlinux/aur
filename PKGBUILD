# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.72.0 # renovate: datasource=github-releases depName=giantswarm/muster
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
sha512sums_x86_64=('75f34f7d27cd880affcc2cab97cbfc6915499cc7ff811af3b252bc4612b48f5ec9f123c0c0f80026d2e0aa38a4631df8de86bfb4e3af7d0b7f23b84a4446b02e')
sha512sums_aarch64=('7043e18672f8576674067d29de734cfa87e51b3cad3e5d3c18209270374fafc93fe9eac2722cfb44f184692a9aab5d9356974438e47813e44330e50dee3d71f6')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
