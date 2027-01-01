# Maintainer: Navon John Lukose <67406856+Magniquick@users.noreply.github.com>
# Contributor: Matteo Nista <m.nista@hotmail.it>
pkgname=xdg-desktop-portal-gtk4-bin
pkgver=1.7.2
pkgrel=1
pkgdesc='GTK4 backend for xdg-desktop-portal (prebuilt release binary)'
arch=('x86_64')
url='https://github.com/JohnRTitor/xdg-desktop-portal-gtk4'
license=('LGPL-2.1-only')
depends=('xdg-desktop-portal' 'gtk4' 'glib2' 'gdk-pixbuf2' 'glibc' 'libgcc')
makedepends=('make')
provides=('xdg-desktop-portal-impl' 'xdg-desktop-portal-gtk4')
conflicts=('xdg-desktop-portal-gtk4' 'xdg-desktop-portal-gtk4-git' 'xdg-desktop-portal-gtk4-printfix')
options=('!strip' '!debug')
# The release binary is unpatched: the local Print fixes live in the -printfix package.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/xdg-desktop-portal-gtk4-linux-x86_64.tar.gz"
        "xdg-desktop-portal-gtk4-$pkgver.tar.gz::$url/releases/download/v$pkgver/xdg-desktop-portal-gtk4-$pkgver.tar.gz")
sha256sums=('d8c9795709339e97aafc7bd5869d8a7ceca3ff4b473e08975ef980bd27f61883'
            'bf750d067b23cf1b167bf6d8a1c520bfe442a2c2ebf8e899c19c96dd7024f1cf')

package() {
  install -Dm755 "$srcdir/xdg-desktop-portal-gtk4" "$pkgdir/usr/lib/xdg-desktop-portal-gtk4"
  cd "$srcdir/xdg-desktop-portal-gtk4-$pkgver"
  make install-data DESTDIR="$pkgdir" PREFIX=/usr LIBEXECDIR=/usr/lib
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
