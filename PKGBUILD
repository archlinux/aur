# Maintainer: rilian-la-te <ria.freelander@gmail.com>

_pkgbase=vala-panel-appmenu
pkgbase=vala-panel-appmenu-valapanel-git
pkgver=26.11.1.r83.g10f8d5f
pkgrel=1
pkgdesc="AppMenu (Global Menu) plugin for vala-panel"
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

pkgname=(
'vala-panel-appmenu-valapanel-git'
'vala-panel-appmenu-schema-git'
)

makedepends=('meson' 'vala' 'git' 'glib2-devel')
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
  meson setup build "${srcdir}/${_pkgbase}" "${_opts[@]}" -Dvalapanel=enabled
  meson compile -C build
}

package_vala-panel-appmenu-valapanel-git()
{
  depends=(
    'gtk3'
    'vala-panel>=24.05'
    'vala-panel-appmenu-glib-git'
    'appmenu-glib-translator'
    'vala-panel-appmenu-schema-git'
  )
  optdepends=(
    'appmenu-gtk-module: for gtk2/gtk3 menus'
    'vala-panel-appmenu-registrar: for DBusMenu registrar'
    'jayatana: for Java applications support'
    'appmenu-qt4: for qt4 menus'
  )
  conflicts=('vala-panel-appmenu-valapanel')
  provides=("vala-panel-appmenu-valapanel=${pkgver}")
  DESTDIR="${pkgdir}" meson install -C build

  rm -rf "${pkgdir}/usr/share/doc" \
         "${pkgdir}/usr/share/licenses" \
         "${pkgdir}/usr/share/glib-2.0"
}

package_vala-panel-appmenu-schema-git()
{
  depends=('glib-2.0')
  conflicts=('vala-panel-appmenu-schema')
  provides=("vala-panel-appmenu-schema=${pkgver}")
  DESTDIR="${pkgdir}" meson install -C build

  rm -rf "${pkgdir}/usr/share/doc" \
         "${pkgdir}/usr/share/licenses" \
         "${pkgdir}/usr/lib" \
         "${pkgdir}/usr/share/vala-panel"
}
