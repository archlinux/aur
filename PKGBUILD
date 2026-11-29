# Maintainer: rilian-la-te <ria.freelander@gmail.com>

_pkgbase=vala-panel-appmenu
pkgbase=vala-panel-appmenu-budgie-git
pkgname=vala-panel-appmenu-budgie-git
pkgver=26.11.1.r83.g10f8d5f
pkgrel=1
pkgdesc="AppMenu (Global Menu) plugin for budgie-panel"
url="https://gitlab.com/vala-panel-project/vala-panel-appmenu"
arch=('i686' 'x86_64')
license=('LGPL3')

_opts=(
  --prefix=/usr
  --libdir=lib
  --libexecdir=lib
  -Dauto_features=disabled
  -Dsystem-lib=enabled
)

makedepends=('meson' 'vala' 'git' 'glib2-devel')
depends=(
  'gtk3'
  'budgie-desktop'
  'vala-panel-appmenu-schema-git'
  'vala-panel-appmenu-glib-git'
  'appmenu-glib-translator'
)
optdepends=(
  'appmenu-gtk-module: for gtk2/gtk3 menus'
  'vala-panel-appmenu-registrar: for DBusMenu registrar'
  'jayatana: for Java applications support'
  'appmenu-qt4: for qt4 menus'
)
conflicts=('vala-panel-appmenu-budgie')
provides=("vala-panel-appmenu-budgie=${pkgver}")

source=("git+https://gitlab.com/vala-panel-project/${_pkgbase}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgbase}"
  ( set -o pipefail
    git describe --long --tags 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  )
}

build() {
  meson setup build "${srcdir}/${_pkgbase}" "${_opts[@]}" -Dbudgie=enabled
  meson compile -C build
}

package() {
  DESTDIR="${pkgdir}" meson install -C build

  rm -rf "${pkgdir}/usr/share/doc" \
         "${pkgdir}/usr/share/glib-2.0" \
         "${pkgdir}/usr/share/licenses"
}
