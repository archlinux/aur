# Maintainer: Keshav Bhatt <keshavnrj@gmail.com>

pkgname=wonderwall
pkgver=9.0.0
pkgrel=1
pkgdesc="Download and change 4K wallpapers: discover, search, set one on every screen and change it automatically"
arch=('x86_64')
url="https://ktechpit.com/USS/public/product.php?slug=wonderwall"
license=('LicenseRef-proprietary')
options=('!strip' '!debug')
depends=(
  'qt6-base'
  'qt6-svg'
)
optdepends=(
  'qt6-wayland: native Wayland window'
)
makedepends=(
  'squashfs-tools'
  'curl'
  'jq'
)

DLAGENTS+=("snap::${BASH_SOURCE[0]%/*}/snap-dlagent.sh %u %o")
source=("${pkgname}-${pkgver}.snap::snap://api.snapcraft.io/v2/snaps/info/wonderwall"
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
  install -Dm755 squashfs-root/usr/bin/wonderwall \
    "${pkgdir}/usr/bin/${pkgname}"

  # Icons (hicolor, every size the app ships)
  for icon in squashfs-root/usr/share/icons/hicolor/*/apps/com.ktechpit.wonderwall.png; do
    size=$(basename "$(dirname "$(dirname "${icon}")")")
    install -Dm644 "${icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/com.ktechpit.wonderwall.png"
  done

  # Desktop file: the snap build rewrites Icon= to ${SNAP}/meta/gui/icon.png;
  # restore it to a plain icon name for the system installation.
  install -Dm644 \
    squashfs-root/usr/share/applications/com.ktechpit.wonderwall.desktop \
    "${pkgdir}/usr/share/applications/com.ktechpit.wonderwall.desktop"
  sed -i 's|^Icon=.*|Icon=com.ktechpit.wonderwall|' \
    "${pkgdir}/usr/share/applications/com.ktechpit.wonderwall.desktop"

  # AppStream metainfo
  install -Dm644 \
    squashfs-root/usr/share/metainfo/com.ktechpit.wonderwall.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/com.ktechpit.wonderwall.metainfo.xml"
}
