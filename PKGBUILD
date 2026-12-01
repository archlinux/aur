# Maintainer: tee < teeaur at duck dot com >
pkgname=starling-office-bin
pkgver=0.5.0
pkgrel=1
pkgdesc='Documents, presentations, and spreadsheets in one free, open source suite'
arch=(x86_64)
url='https://starling.build'
license=(Apache-2.0)
depends=(bash glib2 glibc gtk3 hicolor-icon-theme libinput wayland zlib)
source=("https://github.com/starling-build/starling/releases/download/office-v$pkgver/starling-office_${pkgver}_amd64.deb")
b2sums=('581d1ef1e6f20a50a910cad3be449fc1dd4979a88cb58b8c702fd2d1247d44e588a5884464ce0ef548ed9b09e1566fab19c28efa38a07a8c79820a8ebd04a258')

package() {
  cd "$pkgdir"
  tar -xf "$srcdir"/data.tar.zst
  install -dm755 usr usr/bin usr/lib
  chmod -R 755 usr/share
  install -dm775 usr/share/doc/starling-office
  mv usr/share/{doc,docs}
}
