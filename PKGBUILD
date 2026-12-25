# Maintainer: Hugo Osvaldo Barrera <hugo@barrera.io>
# Contributor: Sebastian Ullrich <echo c2ViYXN0aUBudWxscmkuY2gK|base64 -d>
# Contributor: lishengming.zju <lishengming.zju@gmail.com>
# Maintainer: Solomon Choina <shlomochoina@gmail.com
pkgname=('pidgin-hg') #'libpurple-hg' 'finch-hg')
_hgname=pidgin
pkgver=3.r43860.b9e8642172a1
pkgrel=1
provides=("pidgin" "libpurple")
conflicts=("pidgin" "libpurple")
pkgdesc="Multi-protocol instant messaging client. Latest mercurial build."
arch=('i686' 'x86_64')
url="http://pidgin.im/"
license=('GPL')
depends=('glib2' 'gtk4' 'libadwaita' 'gtksourceview5' 'libspelling'
         'gplugin' 'birb-hg' 'hasl-hg' 'ibis-hg' 'seagull-hg'
         'gstreamer' 'gst-plugins-base-libs' 'json-glib' 'libsoup3'
         'pango' 'qrencode' 'libsecret')
optdepends=(
    'ca-certificates: SSL CA certificates')
makedepends=('mercurial' 'meson' 'ninja' 'gobject-introspection' 'gi-docgen'
             'gettext' 'libx11' 'clang' 'lld' 'glib2-devel')
options=('!libtool')
source=('pidgin::hg+https://keep.imfreedom.org/pidgin/pidgin#branch=default')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir"/pidgin

  printf "3.r%s.%s" "$(hg identify -n)" "$(hg identify -i)"
}

build() {
   export CC=clang
   export CXX=clang++
   export CC_LD=lld
   arch-meson pidgin build \
     -Dlibsecret=enabled \
     -Ddoc=true \
     -Dunity-integration=disabled

  ninja -C build
}

package(){
  # For linking
  DESTDIR=$pkgdir ninja -C build install

}
