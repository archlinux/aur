# Maintainer: spectroman <spectroman at spectronet dot org>
#
# resinview-bin: the release tarball built by resinview's CI, from its
# website's download library (each file checked against its published
# SHA-256 there). Updated by the "aur" job of resinview's tag pipeline:
# pkgver and sha256sums below are rewritten for each release.

pkgname=resinview-bin
pkgver=0.9.3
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
sha256sums=('edd9c3c9067a3e4e587b6b86c4901823ce7ca77865d8fc8262bec3cb240dcb07')

package() {
  cd "resinview-v${pkgver}-linux-amd64"
  install -Dm755 bin/resinview -t "${pkgdir}/usr/bin/"
  cp -r share "${pkgdir}/usr/"
  find "${pkgdir}/usr/share" -type f -exec chmod 644 {} +
  find "${pkgdir}/usr/share" -type d -exec chmod 755 {} +
}
