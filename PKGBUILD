# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: torculus <20175597+torculus@users.noreply.github.com>

pkgname=draughts
pkgver=2.4.1
pkgrel=1
license=('GPL-3.0-or-later')
pkgdesc='A comprehensive draughts (checkers) game for GNOME.'
url='https://github.com/tobagin/Draughts'
arch=('x86_64' 'aarch64')
depends=(
    'gtk4'
    'libadwaita'
    'gdk-pixbuf2'
    'libgee'
    'json-glib'
    'libsoup3'
    'dconf'
    'glibc'
    'glib2'
    'cairo'
    'hicolor-icon-theme'
    'gstreamer'
)
makedepends=(
    'meson'
    'vala'
    'blueprint-compiler'
    'itstool'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('a7e7ada0811c7be0dfe203cad2aec0437ab42da1023769005964f1a0228f5089281076d5df5cc2f84a9762544bab345273ee3abe25d1331fa9974d2bb2b581d2')

prepare() {
    # delete glib-compile-schemas from install
    sed -i '87d' ${srcdir}/Draughts-${pkgver}/data/meson.build
}

build() {
    arch-meson Draughts-${pkgver} build
    meson compile -C build
}

check() {
    meson test -C build --print-errorlogs
}

package() {
    meson install -C build --destdir "$pkgdir"
}

