# Maintainer: agony <27015 at riseup dot net>
# Contributor: theonegis
# SPDX-License-Identifier: 0BSD

pkgname=ibis-office-bin
pkgver=0.8.14
pkgrel=1
pkgdesc='Rust and GPU-powered office suite for Word, Excel, and PowerPoint documents'
arch=('x86_64')
url='https://github.com/ibisjp/ibis-office'
license=('AGPL-3.0-only')
depends=(
  'desktop-file-utils'
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'shared-mime-info'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
)
provides=("ibis-office=$pkgver")
conflicts=('ibis-office')
options=('!strip' '!debug')
_appimage="ibisOffice-$pkgver-Linux.AppImage"
source=("$url/releases/download/v$pkgver/$_appimage")
noextract=("$_appimage")
sha256sums=('1c231999106ca1fb09197ea8fd6b4f03d8ec3b21e8d1c57aa6965a5abe431653')

prepare() {
  # The upstream AppImage runtime can extract the payload without FUSE.
  rm -rf squashfs-root
  install -m755 "$_appimage" appimage-extractor
  ./appimage-extractor --appimage-extract
}

package() {
  cd "$srcdir/squashfs-root"

  install -Dm755 usr/bin/ibisOffice "$pkgdir/usr/bin/ibisOffice"
  install -Dm755 usr/lib/libibis_vba.so "$pkgdir/usr/lib/libibis_vba.so"
  install -Dm644 usr/share/applications/ibisoffice.desktop \
    "$pkgdir/usr/share/applications/ibisoffice.desktop"

  # Install application icons and use the system theme for shared MIME icons.
  local icon
  for icon in usr/share/icons/hicolor/*/apps/ibisoffice.png; do
    install -Dm644 "$icon" "$pkgdir/$icon"
  done

  install -Dm644 -t "$pkgdir/usr/share/ibisOffice/artborders" \
    usr/share/ibisOffice/artborders/*
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    usr/share/doc/ibisOffice/{LICENSE,NOTICE,Carlito-OFL.txt,third-party-licenses.md}
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" \
    usr/share/doc/ibisOffice/COMMERCIAL-LICENSE.md
}
