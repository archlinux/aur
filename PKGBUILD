# Maintainer: swim <swim853279614@163.com>
pkgname=plasma-lyrics-git
pkgver=0.4.5.r125.gadebdae
pkgrel=1
pkgdesc='Native synchronized desktop lyrics widget for Plasma 6'
arch=('x86_64')
url='https://github.com/swim233/plasma-lyrics'
license=('GPL-2.0-only')
# Arch ships the KF6 libraries without a kf6- prefix. libplasma and ksvg are
# named explicitly rather than leaned on through plasma-workspace, because the
# QML this widget imports comes from them directly. kdeclarative owns
# org.kde.kquickcontrols, whose ColorButton the config dialog needs -- missing
# it breaks only the config dialog, so the widget itself still looks fine.
# glibc, libgcc and libstdc++ are what the binaries actually link against; every
# other entry only satisfies them by accident, which is what namcap reports.
# zlib is linked directly by the QQ provider (QRC payloads are a zlib stream
# under the cipher), so it is a real linkage rather than one satisfied by
# accident through Qt. fontconfig likewise: the QML module lists every font
# family's names in other languages through FcFontList itself.
depends=('plasma-workspace' 'libplasma' 'kirigami' 'ksvg' 'ki18n' 'kdeclarative'
         'qt6-base' 'qt6-declarative' 'zlib' 'fontconfig' 'glibc' 'libgcc' 'libstdc++')
# gettext supplies msgfmt, which builds the translation catalogues.
makedepends=('git' 'cmake' 'ninja' 'extra-cmake-modules' 'gettext')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  # The describe and the sed have to stay apart: a pipeline reports the exit
  # status of its last command, so piping a failed describe into sed yields an
  # empty version and a successful status, and the fallback never runs. The
  # fallback only fires on a clone that carries no tags at all; its base is
  # project(VERSION) in CMakeLists.txt, which the release commit sets to the
  # tag's version, so such a build never sorts below the released package.
  # makepkg accepts a version with an empty base, so a CMakeLists.txt the sed
  # no longer matches has to fail here instead.
  local described base
  if described=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s' "$described" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    base=$(sed -n 's/^project(plasma-lyrics VERSION \([0-9.]*\).*/\1/p' CMakeLists.txt)
    [[ -n $base ]] || return 1
    printf '%s.r%s.g%s' "$base" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

build() {
  # None rather than Release: it leaves the compiler flags to makepkg.conf, so
  # the package picks up Arch's hardening and debug-package settings instead of
  # CMake's own -O3 -DNDEBUG. No production code path relies on assert().
  cmake -S "$pkgname" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
