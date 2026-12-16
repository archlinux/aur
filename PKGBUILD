# Maintainer:  Hildigerr Vergaray <Maintainer@YmirSystems.com>
# Contributer: Jaroslav Lichtblau <dragonlord@aur.archlinux.org>

pkgname=pipewalker
pkgver=1.2
pkgrel=1
pkgdesc="Pieces of a computer network are to be turned, to make all computers connected to the same network"
arch=('i686' 'x86_64')
url="https://github.com/artemsen/pipewalker"
old_url="http://pipewalker.sourceforge.net/" #TODO: create pkg for any missing additional themes
license=('GPL')
depends=('sdl3')
makedepends=('meson' 'ninja')
install=$pkgname.install
source=(https://github.com/artemsen/$pkgname/archive/refs/tags/v$pkgver.tar.gz)
sha256sums=('e3815922bfd71184ace776cf428fc6b393073bee845a69d0aed7b7da69fd0566')

prepare() {
  cd "${srcdir}"/$pkgname-$pkgver

  meson setup --prefix=/usr --buildtype=release build
}

build() {
  cd "${srcdir}"/$pkgname-$pkgver

  ninja -C build
}

package() {
  cd "${srcdir}"/$pkgname-$pkgver

  DESTDIR="${pkgdir}" ninja -C build install
}
