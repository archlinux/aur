# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweeter-bin
_pkgname=sweeter
pkgver=0.1.0
pkgrel=1
pkgdesc="Graphical greeter for greetd"
arch=('x86_64')
url="https://github.com/sweetwm/sweeter"
license=('GPL-3.0-or-later')
options=('!debug')
depends=('glibc' 'wayland' 'libxkbcommon' 'cairo' 'pango' 'glib2'
         'libjpeg-turbo' 'greetd' 'cage')
optdepends=('inter-font: the font the default theme asks for')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=('etc/sweeter/config.toml')
source_x86_64=("$_pkgname-$pkgver-$CARCH-linux.tar.xz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$CARCH-linux.tar.xz")
sha256sums_x86_64=('2c6dc4d4983776caee8cfb4b4ba83c79662d3def72836a403e84ba5eab4ce4f3')

package() {
  # the tarball holds usr/ and etc/sweeter, built with -Dsystem_files=true
  cp -a usr etc "$pkgdir/"
}
