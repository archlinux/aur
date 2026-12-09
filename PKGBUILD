# Maintainer: Konstantin Liberty <jon9097 at gmail dot com>

pkgname=obs-branch-output-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="OBS Studio plugin: Branch Output filter"
arch=('x86_64')
url="https://github.com/OPENSPHERE-Inc/branch-output"
license=('GPL-2.0-only')
depends=('obs-studio>=30.1.0')
conflicts=('obs-branch-output')

source=("https://github.com/OPENSPHERE-Inc/branch-output/releases/download/${pkgver}/osi-branch-output-${pkgver}-x86_64-linux-gnu.deb")
sha512sums=('12001ed3532ffb904d3edaa74cc60305b2324015156f12acfc119f4da0251041e15edfd972683f29f35911dd594a51a756e35ce10246d7bbab8bb662d1edce90')

prepare() {
  cd "${srcdir}"
  bsdtar -xf data.tar.*
}

package() {
  cd "${pkgdir}"

  install -d usr/lib/obs-plugins
  install -d usr/share/obs/obs-plugins/obs-branch-output

  cp -a "${srcdir}"/usr/lib/x86_64-linux-gnu/obs-plugins/. usr/lib/obs-plugins/
  cp -a "${srcdir}"/usr/share/obs/obs-plugins/osi-branch-output/. \
        usr/share/obs/obs-plugins/obs-branch-output/
}
