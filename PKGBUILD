# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.80.1 # renovate: datasource=github-releases depName=giantswarm/muster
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
sha512sums_x86_64=('022802e2a319441d4fa3f6c7624e20a8824ec22b58b0ccc5212a3d6a1273cb06b3e69da47429f8ccf1bc62b28dd46d668f5dd2410f7b0e765501c7f34d27087d')
sha512sums_aarch64=('f96af73cd94225cfeb93780a363509556c7c8e3f35afd582686317fab1310cff8706d282406a9813156bbb1724d7a3a66f50b52f7a8e2f1a0ee7a29797203308')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
