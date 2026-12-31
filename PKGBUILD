# Maintainer: D. Can Celasun <can[at]dcc[dot]im>
pkgname=aws-nuke-bin
pkgdesc='Nuke a whole AWS account and delete all its resources.'
pkgver=3.70.0
pkgrel=1
arch=('x86_64' 'aarch64' 'armv7h')
url=https://github.com/ekristen/aws-nuke
license=('MIT')
provides=('aws-nuke')
conflicts=('aws-nuke')
_src="${url}/releases/download/v${pkgver}/aws-nuke-v${pkgver}-linux"
source_x86_64=("$_src"-amd64.tar.gz)
source_aarch64=("$_src"-arm64.tar.gz)
source_armv7h=("$_src"-arm7.tar.gz)
sha256sums_x86_64=('2a4937f877659a847304af51134f2834644b66b2043b9b1060c3d19433d19c52')
sha256sums_aarch64=('09dad3e2ac600a5d42579cfffb73db72e286ad3e02016a144869dfe49fc3cc14')
sha256sums_armv7h=('1a2dfb0e2dd4ca58998fb247065efa282da400e2c9728c4a0bc26b79f6eed8a2')

package() {
  install -Dm755 "${srcdir}/aws-nuke" -t "$pkgdir"/usr/bin
}
