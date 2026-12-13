pkgname=sfptool-bin
pkgver=1.11.2
pkgrel=1
pkgdesc="Desktop utility for reading and programming SFP and QSFP transceivers"
arch=('x86_64')
url="https://jonasled.dev/jonasled/sfp-tool"
license=('GPL3')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
makedeps=('binutils')
provides=('sfptool')
conflicts=('sfptool')
source=("sfp-tool_1.11.2_amd64.deb::https://s3.jonasled.de/sfp-tool/linux/x86_64/sfp-tool_1.11.2_amd64.deb")
sha256sums=('028b642a75e68470a0152926d3f227929c7555a2fddc2d05758245ccb658e76c')

package() {
  cd "$srcdir"
  local data_archive
  ar x "sfp-tool_1.11.2_amd64.deb"
  tar -xvf data.tar.* -C "$pkgdir/"
}
