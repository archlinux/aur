# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Dmitry Kharitonov <arch[at]nano-model[dot]com>
# Contributor: archtux <antonio dot arias99999 at gmail dot com>

_name=noblenote
pkgname="${_name}-git"
epoch=1
pkgver=1.5.0.r0.a25b01d
pkgrel=2
pkgdesc="nobleNote aims to be a lightweight, open source alternative to Evernote and OneNote."
url="https://github.com/hakaishi/nobleNote"
arch=('i686' 'x86_64')
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
depends=('qt6-base' 'qt6-svg')
makedepends=('git' 'qt6-tools')

source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {    
  cd "$srcdir/nobleNote"
  git describe --tags --long | sed "s/^v//; s/\-/.r/;s/\-g/./"
}

prepare() {
  cd "$srcdir/nobleNote"
  
  # Add the missing QScreen header so that QWidget::screen() can be used
  sed -i '/#include "note.h"/a #include <QScreen>' src/note.cpp

  # Add the missing QFileInfo header so that references to it do not fail
  sed -i '/#include "fileiconprovider.h"/a #include <QFileInfo>' src/fileiconprovider.cpp
}

build() {
   cd $srcdir/nobleNote

   echo "  -> Executing \"qmake6\"..."
   qmake6

   echo "  -> Executing \"make\"..."
   make
}

package() {
   cd $srcdir/nobleNote
   make INSTALL_ROOT=$pkgdir install
   
   # Desktop icon
   install -Dm644 "${_name}.desktop" "$pkgdir/usr/share/applications/${_name}.desktop"
   sed -i 's|Icon=noblenote|Icon=/usr/share/pixmaps/noblenote-icons/noblenote|' "$pkgdir/usr/share/applications/${_name}.desktop"

   # LICENSE
   install -Dm644 COPYING $pkgdir/usr/share/licenses/$pkgname/LICENSE
}

