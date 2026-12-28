# Maintainer: agony <27015 at riseup dot net>
# Contributor: theonegis

pkgname=ibis-office-bin
pkgver=0.8.14
pkgrel=1
pkgdesc='Rust and GPU-powered office suite for Word, Excel and PowerPoint files (prebuilt)'
arch=('x86_64')
url='https://github.com/ibisjp/ibis-office'
license=('AGPL-3.0-only')
depends=(
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
)
provides=("ibis-office=${pkgver}")
conflicts=('ibis-office')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_release}/ibisOffice-${pkgver}-Linux.AppImage")
noextract=("ibisOffice-${pkgver}-Linux.AppImage")
sha256sums_x86_64=('1c231999106ca1fb09197ea8fd6b4f03d8ec3b21e8d1c57aa6965a5abe431653')

prepare() {
  rm -rf squashfs-root
  install -m755 "ibisOffice-${pkgver}-Linux.AppImage" appimage-extractor
  ./appimage-extractor --appimage-extract > /dev/null
}

package() {
  cd squashfs-root/usr
  install -Dm755 bin/ibisOffice -t "${pkgdir}/usr/bin"
  install -Dm755 lib/libibis_vba.so -t "${pkgdir}/usr/lib"
  install -Dm644 share/applications/ibisoffice.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 share/mime/packages/ibisoffice.xml -t "${pkgdir}/usr/share/mime/packages"
  local icon
  for icon in share/icons/hicolor/*/apps/ibisoffice.png; do
    install -Dm644 "${icon}" "${pkgdir}/usr/${icon}"
  done
  install -Dm644 share/ibisOffice/artborders/* -t "${pkgdir}/usr/share/ibisOffice/artborders"
  install -Dm644 share/doc/ibisOffice/NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
