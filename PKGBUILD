# Maintainer: Xu Che <chrisxuche (at) gmail (dot) com>

pkgname=gyroflow-ofx-bin
pkgver=3.0.1
pkgrel=1
arch=('x86_64')
pkgdesc="Gyroflow OpenFX plugin"
url="https://github.com/gyroflow/gyroflow-plugins"
license=('GPL3')
depends=('glibc' 'libgcc' 'libglvnd')
makedepends=( )
optdepends=('gyroflow: Export gyroflow project file for the plugin to use.')
options=('!debug')

source=("${pkgname}-${pkgver}.zip::${url}/releases/download/v${pkgver}/Gyroflow-OpenFX-linux.zip")
sha512sums=('cab599ce23b733c65ce3341c5a203e3435c136da0b24d1f07be06e9a854f8596f57fca288277e5c457607e520a16d79b0d2413335d192b85969d16b343f40360')


package() {
  mkdir -p "${pkgdir}/usr/OFX/Plugins"
  mv Gyroflow.ofx.bundle --target-directory="${pkgdir}/usr/OFX/Plugins/"
}
