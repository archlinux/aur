# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="appimagetool"
pkgname="${_pkgname}-git"
pkgver=r89.11d54c9
pkgrel=1
epoch=1
pkgdesc="Low-level tool to generate an AppImage from an existing AppDir"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'x86_64'
)
url="https://github.com/AppImage/${_pkgname}"
license=(
  'MIT'
)
depends=(
  'curl'
  'glib2'
  'glibc'
  'gpgme'
  'hicolor-icon-theme'
  'libgcc'
  'libgcrypt'
  'libstdc++'
  'squashfs-tools'
)
makedepends=(
  'cmake>=3.21'
  'git'
)
optdepends=(
  'zsync: for binary delta updates'
)
provides=(
  "${_pkgname}=${pkgver%.r0.g*}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${url##*/}"
source=(
  "${_pkgsrc}::git+${url}.git"
)
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgsrc}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "${srcdir}/${_pkgsrc}"
  git cherry-pick -n --empty=drop d120a8c5f5bb5260aab15b2bc5c9707b49b7af2a
}

build() {
  # export CFLAGS+=" -Wno-error=int-conversion"
  local cmake_options=(
    -B "${_pkgsrc}/build"
    -S "${_pkgsrc}"
    -G 'Unix Makefiles'
    -W no-author
    -D CMAKE_BUILD_TYPE:STRING='None'
    -D CMAKE_INSTALL_PREFIX:PATH='/usr'
  )

  cd "${srcdir}"
  cmake "${cmake_options[@]}"
  cmake --build "${cmake_options[1]}"
}

package() {
  cd "${srcdir}"
  DESTDIR="${pkgdir}" cmake --install "${_pkgsrc}/build"

  cd "${_pkgsrc}"
  install -vDm644 "README.md" -t "${pkgdir}/usr/share/doc/${_pkgname}"
  install -vDm644 "LICENSE"   -t "${pkgdir}/usr/share/licenses/${_pkgname}"
}
