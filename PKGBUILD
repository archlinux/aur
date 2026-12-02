# Maintainer: Jaël Champagne Gareau <gareau_jael@hotmail.com>
# Contributor:
pkgname=clustertool-bin
pkgver=5.0.0
pkgrel=1
pkgdesc="Tool to help bootstrap a Kubernetes cluster"
arch=('x86_64')
url="https://truecharts.org"
license=('AGPL-3.0-only')
options=("!debug")
source=("https://github.com/trueforge-org/clustertool/releases/download/v${pkgver}/clustertool_${pkgver}_linux_amd64.pkg.tar.zst")
sha256sums=('eb428d475debaa38bd33b4b0b502e3cb291965a72eac5b5b5bf073d041f3dd2b')

package() {
  # Extract the main package, excluding debug files and metadata
  bsdtar --exclude=.MTREE --exclude=.PKGINFO -xf "${srcdir}/clustertool_${pkgver}_linux_amd64.pkg.tar.zst" -C "$pkgdir"
}
