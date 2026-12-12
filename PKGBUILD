# Maintainer: Keshav Bhatt <keshavnrj@gmail.com>

pkgname=torrhunt
pkgver=3.0.0
pkgrel=1
pkgdesc="Search torrents and open them in your torrent client"
arch=('x86_64')
url="https://ktechpit.com/USS/public/product.php?slug=torrhunt"
license=('LicenseRef-proprietary')
options=('!strip' '!debug')
depends=(
  'qt6-base'
  'qt6-svg'
  'libxkbcommon'
  'libxcb'
  'libglvnd'
)
makedepends=(
  'squashfs-tools'
  'curl'
  'jq'
)

DLAGENTS+=("snap::${BASH_SOURCE[0]%/*}/snap-dlagent.sh %u %o")
source=("${pkgname}-${pkgver}.snap::snap://api.snapcraft.io/v2/snaps/info/torrhunt"
  snap-dlagent.sh)
sha256sums=('SKIP'
            'c880bdde94b5d41416f14303e50380442404e21596223516de32c32d3cc96357')

prepare() {
  cd "${srcdir}"
  unsquashfs -no-progress "${pkgname}-${pkgver}.snap"
}

package() {
  cd "${srcdir}"

  # Binary
  install -Dm755 squashfs-root/usr/bin/torrhunt \
    "${pkgdir}/usr/bin/${pkgname}"

  # Icons
  install -dm755 "${pkgdir}/usr/share"
  cp -r squashfs-root/usr/share/icons "${pkgdir}/usr/share/"

  # Desktop file: the snap build rewrites Icon= to ${SNAP}/meta/gui/icon.png;
  # restore it to a plain icon name for the system installation.
  install -Dm644 \
    squashfs-root/usr/share/applications/com.ktechpit.torrhunt.desktop \
    "${pkgdir}/usr/share/applications/com.ktechpit.torrhunt.desktop"
  sed -i 's|^Icon=.*|Icon=com.ktechpit.torrhunt|' \
    "${pkgdir}/usr/share/applications/com.ktechpit.torrhunt.desktop"

  # AppStream metainfo
  install -Dm644 \
    squashfs-root/usr/share/metainfo/com.ktechpit.torrhunt.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/com.ktechpit.torrhunt.metainfo.xml"
}
