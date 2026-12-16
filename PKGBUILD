# Maintainer: spectroman <spectroman at spectronet dot org>
#
# resinview-bin: the release tarball built by resinview's CI, from its
# website's download library (each file checked against its published
# SHA-256 there). Updated by resinview's tag pipeline: "aur:check" sets
# pkgver and sha256sums (packaging/aur/update.sh), builds and tries the
# package in Arch Linux, then "aur" pushes it.

pkgname=resinview-bin
pkgver=0.9.4
pkgrel=1
pkgdesc="Prepare and check resin (MSLA) prints: orient, support, hollow and slice STL to .pm7, analyse sliced files"
arch=('x86_64')
url="https://resinview.spectronet.org"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'hicolor-icon-theme')
optdepends=('xdg-desktop-portal: the desktop'"'"'s own file dialogs (with its KDE or GTK backend)'
            'kdialog: file dialogs on KDE without the portal'
            'zenity: file dialogs elsewhere without the portal')
provides=('resinview')
conflicts=('resinview')
options=('!strip' '!debug')
source=("https://resinview.spectronet.org/downloads/v${pkgver}/resinview-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('962bf8fe98c3c9f4328f36e74d32cca5101395e3cb2c5a3b1f15338e06c9ea3b')

package() {
  cd "resinview-v${pkgver}-linux-amd64"
  install -Dm755 bin/resinview -t "${pkgdir}/usr/bin/"
  cp -r share "${pkgdir}/usr/"
  find "${pkgdir}/usr/share" -type f -exec chmod 644 {} +
  find "${pkgdir}/usr/share" -type d -exec chmod 755 {} +
}
