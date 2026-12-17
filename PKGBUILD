# Maintainer: Network Jack <Network_Jack@null.net>

pkgbase=zoitechat-otr
pkgname=${pkgbase}-git
pkgver=r58.a6b795e
pkgrel=1
pkgdesc="Off-The-Record (OTR) support for ZoiteChat"
arch=('x86_64' 'x86_64_v3' 'pentium4')
url="https://github.com/ZoiteChat/zoitechat-otr"
license=('GPLv2')
depends=('libgcrypt' 'libotr' 'zoitechat')
makedepends=('git' 'meson' 'ninja')
provides=("${pkgbase}-git")
conflicts=("${pkgbase}-git")
install=
source=("${pkgname}::git+https://github.com/ZoiteChat/zoitechat-otr.git")
sha256sums=('SKIP')


pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  arch-meson "${pkgname}" build -Dlocal_install=false
  meson compile -C build
}

package() {
  meson install -C build --destdir "${pkgdir}"
}
