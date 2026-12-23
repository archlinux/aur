pkgname=folio-git
pkgver=26.01.r9.g7b7f612
pkgrel=1
pkgdesc="Beautiful Markdown note-taking app for GNOME (git version)"
arch=('x86_64')
url="https://github.com/toolstack/Folio"
license=('GPL-3.0-or-later')
depends=(
  'dconf'
  'glib2'
  'glibc'
  'gtk4'
  'gtksourceview5'
  'libadwaita'
  'libgee'
  'pango'
)
makedepends=('blueprint-compiler' 'gettext' 'git' 'glib2-devel' 'meson' 'vala')
provides=("folio=${pkgver}")
conflicts=('folio' 'folio-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd Folio
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  arch-meson Folio build
  meson compile -C build
}

package() {
  meson install -C build --destdir "${pkgdir}"
}
