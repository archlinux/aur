pkgname=sfptool-bin
pkgver=1.11.1
pkgrel=1
pkgdesc="Desktop utility for reading and programming SFP and QSFP transceivers"
arch=('x86_64')
url="https://jonasled.dev/jonasled/sfp-tool"
license=('GPL3')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
makedeps=('binutils')
provides=('sfptool')
conflicts=('sfptool')
source=("sfp-tool_1.11.1_amd64.deb::https://s3.jonasled.de/sfp-tool/linux/x86_64/sfp-tool_1.11.1_amd64.deb")
sha256sums=('20b5ad0988c22c377796a4ee215cb2a509f1a5acb84ca660be6790ba3a915874')

package() {
  cd "$srcdir"
  local data_archive
  ar x "sfp-tool_1.11.1_amd64.deb"
  tar -xvf data.tar.* -C "$pkgdir/"
}
