# Maintainer: rilian-la-te <ria.freelander@gmail.com>

_opts=(
	--prefix=/usr
	--libdir=lib
	--libexecdir=lib
	-Dauto_features=disabled
)

pkgname=(
'vala-panel-appmenu-glib-git'
)

makedepends=('meson' 'vala' 'gobject-introspection' 'glib2-devel' 'git')

_pkgbase=vala-panel-appmenu
pkgbase=${_pkgbase}-glib-git
pkgver=26.11.1.r82.gb9d21b9
pkgrel=2
pkgdesc="AppMenu (Global Menu) plugin - GLib common library"
replaces=('vala-panel-appmenu-common-git')
depends=('xcb-util-wm' 'libxcb' 'appmenu-glib-translator' 'json-glib' 'glib2')
url="https://gitlab.com/vala-panel-project/vala-panel-appmenu"
arch=('i686' 'x86_64')
license=('LGPL3')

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
  meson "${_opts[@]}" build "${srcdir}/${_pkgbase}"
  meson compile -C build
}

package() {
  DESTDIR="${pkgdir}" meson install -C build
}
