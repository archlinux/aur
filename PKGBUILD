# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=muster
pkgname=$_pkgname-bin
pkgver=5.69.0 # renovate: datasource=github-releases depName=giantswarm/muster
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
sha512sums_x86_64=('0a4572a3a61d9e3ca923105465cabe7d3a8ed38f5e168a447644ad48c7c0d0e62226eec0c81aefee057b311b183c1e28fef03db0f05e066034db546aa80e5dcd')
sha512sums_aarch64=('2466a7f15e8e985aab3c8abbcb6a6b32c7ea55c5ef5768e4e512d3b30c02d66d84cc780d3ead0ee4eb74164c23cb4b70dee1527a437ee9e8439fd836ace418c3')

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
