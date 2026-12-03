# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.68.0 # renovate: datasource=github-releases depName=giantswarm/muster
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
sha512sums_x86_64=('ce3ce102a014666e8aef777f8d84253c394dbe87fbfd075268c186aa597b7cdc4a98aef6eb177dd4eb5af81a1b6850742dcbe1b84697f98409e3c56501c585b8')
sha512sums_aarch64=('e59001c56f97d15cf631bab8bbb259348ac9ceb8121f3e985c30bfe9aec2aa26b08a4424beaa28886c0e700786449acf71f1f3c3da0383753d18c2ab0834e43e')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
