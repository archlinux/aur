# Maintainer: theonegis
# SPDX-License-Identifier: 0BSD

pkgname=ibis-office-bin
pkgver=0.8.11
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
sha256sums=('20dcdddb1e92704c6906dcfbc2fbcac6989b3aa883a4210cf17d1fd1063c91e0')

prepare() {
  # The upstream AppImage runtime can extract the payload without FUSE.
  rm -rf squashfs-root
  install -m755 "$_appimage" appimage-extractor
  ./appimage-extractor --appimage-extract
}

package() {
  cd "$srcdir/squashfs-root"

  install -Dm755 usr/bin/ibisOffice "$pkgdir/usr/bin/ibisOffice"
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
