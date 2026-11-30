# Maintainer: Zen Wen <zen.8841@gmail.com>
# Contributor: Kristopher James Kent <kris@kjkent.dev>

pkgname='imsprog'
_pkgname='IMSProg'
depends=('libusb>=1.0.20' 'qt6-base' 'hicolor-icon-theme' 'libftdi' 'glibc' 'libgcc' 'libstdc++')
makedepends=('cmake>=3.10.0' 'qt6-tools')
url="https://github.com/bigbigmdm/$pkgname"
pkgver=1.9.2
pkgrel=2
arch=('x86_64')
license=('GPL-3.0-only')
pkgdesc='I2C, SPI and MicroWire EEPROM/flash chip programmer for CH341a devices.'
source=("${pkgname}-v${pkgver}.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")

b2sums=('61efe4f2568d4875ff2753c21f581fab652550c95527bf50efeac57c246d32b1f0a3ab4fe4a892fb0cd6b969360e67543dd238fd533820c03520b846d8d137f7')

_srcprefix="$_pkgname-$pkgver/$_pkgname"
_srcdirs=(
  "${_srcprefix}_editor"
  "${_srcprefix}_programmer"
  "${_srcprefix}_database_update"
)

build() {
  local srcdir

  # Same defaults for Arch package guidelines. Commented if unused by project.
  # https://wiki.archlinux.org/title/CMake_package_guidelines
  local cmakeopts=(
    -Wno-dev
    -D 'CMAKE_BUILD_TYPE=None'
    #-D 'CMAKE_INSTALL_LIBDIR=lib'
    #-D "CMAKE_INSTALL_LIBEXECDIR=lib/$pkgname"
    -D 'CMAKE_INSTALL_PREFIX=/usr'
    -D 'CMAKE_SKIP_INSTALL_RPATH=YES'
    -D 'CMAKE_SKIP_RPATH=YES'
    #-D 'FETCHCONTENT_FULLY_DISCONNECTED=ON'
  )

  for srcdir in "${_srcdirs[@]}"; do
    local bindir="$srcdir/build"

    cmake "${cmakeopts[@]}" -S "$srcdir" -B "$bindir"
    cmake --build "$bindir" --parallel
  done
}

package() {
  local bindir

  for bindir in "${_srcdirs[@]/%//build}"; do
    DESTDIR="$pkgdir" cmake --install "$bindir"
  done
}
