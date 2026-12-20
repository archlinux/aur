# Maintainer: Matt Quintanilla <matt at matt quintanilla . xyz>
pkgname="fbpanel3p-git"
_pkgname="fbpanel3p"
pkgver=r59.738fe14
pkgrel=1
pkgdesc='a lightweight desktop panel based on fbpanel'
arch=('x86_64')
url="https://github.com/berte/fbpanel3p"
license=('GPL-3.0-or-later')
depends=('gtk4')
makedepends=('git')
optdepends=("gtk3: for the gtk3 backend" "libpulse: for the volume plugin" "libpipewire: for the volume plugin")
source=("git+https://github.com/berte/fbpanel3p.git#branch=fbpanel-gtk4-dev")
md5sums=('SKIP')
provides=('fbpanel3p' 'fbpanel')
conflicts=('fbpanel3p' 'fbpanel')


pkgver() {
    cd "$_pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}


build() {
   cd "$_pkgname"
  ./configure
  make
  }

package() {
cd "$_pkgname"
make PREFIX=/usr DESTDIR="$pkgdir" install
}
