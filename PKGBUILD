# Maintainer: spectroman <spectroman at spectronet dot org>
#
# resinview-bin: the release tarball built by resinview's CI, from its
# website's download library (each file checked against its published
# SHA-256 there). Updated by the "aur" job of resinview's tag pipeline:
# pkgver and sha256sums below are rewritten for each release.

pkgname=resinview-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Prepare and check resin (MSLA) prints: orient, support, hollow and slice STL to .pm7, analyse sliced files"
arch=('x86_64')
url="https://resinview.spectronet.org"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'hicolor-icon-theme')
optdepends=('kdialog: file dialogs on KDE'
            'zenity: file dialogs elsewhere')
provides=('resinview')
conflicts=('resinview')
options=('!strip' '!debug')
source=("https://resinview.spectronet.org/downloads/v${pkgver}/resinview-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('788d19a57b0f274c19b14d17aca0de21216188a8379a79e4dfb839681d3eb233')

package() {
  cd "resinview-v${pkgver}-linux-amd64"
  install -Dm755 bin/resinview -t "${pkgdir}/usr/bin/"
  cp -r share "${pkgdir}/usr/"
  find "${pkgdir}/usr/share" -type f -exec chmod 644 {} +
  find "${pkgdir}/usr/share" -type d -exec chmod 755 {} +
}
