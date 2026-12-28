pkgname=sfptool-bin
pkgver=1.12.1
pkgrel=1
pkgdesc="Desktop utility for reading and programming SFP and QSFP transceivers"
arch=('x86_64')
url="https://jonasled.dev/jonasled/sfp-tool"
license=('GPL3')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
makedeps=('binutils')
provides=('sfptool')
conflicts=('sfptool')
source=("sfp-tool_1.12.1_amd64.deb::https://s3.jonasled.de/sfp-tool/linux/x86_64/sfp-tool_1.12.1_amd64.deb")
sha256sums=('b9f17e6697e7064f10e15c2fb3fb3d61952c91a1519ba1eff36764c5a10047aa')

package() {
  cd "$srcdir"
  local data_archive
  ar x "sfp-tool_1.12.1_amd64.deb"
  tar -xvf data.tar.* -C "$pkgdir/"
}
