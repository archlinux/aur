# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.67.0 # renovate: datasource=github-releases depName=giantswarm/muster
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
sha512sums_x86_64=('c650cdfbc611c48253073e52bab282bbd34adeb9d8cb39dfd8a484c88ed1279987344f7ac471b9f2e1c350ff4e9fe3c928f56eb8d4553847796a1a1c0bca6908')
sha512sums_aarch64=('d96e037a0c2a324409d43377dcd72fd6bb4fad7214124ec0e6b44487679a2b9d06d57ddae2a2ae08e77d084be51138621ef5767712b9479e9538e0c8c57bb94d')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
