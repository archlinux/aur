# Maintainer: Jaël Champagne Gareau <gareau_jael@hotmail.com>
# Contributor:
pkgname=clustertool-bin
pkgver=5.2.0
pkgrel=1
pkgdesc="Tool to help bootstrap a Kubernetes cluster"
arch=('x86_64')
url="https://truecharts.org"
license=('AGPL-3.0-only')
options=("!debug")
source=("https://github.com/trueforge-org/clustertool/releases/download/v${pkgver}/clustertool_${pkgver}_linux_amd64.pkg.tar.zst")
sha256sums=('243e45e21236571419f586983d45f2e861b3f42edcbfff04e2ed1e71dcade8cc')

package() {
  # Extract the main package, excluding debug files and metadata
  bsdtar --exclude=.MTREE --exclude=.PKGINFO -xf "${srcdir}/clustertool_${pkgver}_linux_amd64.pkg.tar.zst" -C "$pkgdir"
}
