# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=bionic_translation-git
_pkgname="${pkgname%-git}"
pkgver=r130.6253dec
pkgrel=1
pkgdesc='A set of libraries for loading bionic-linked .so files on musl/glibc'
url='https://gitlab.com/android_translation_layer/bionic_translation'
arch=(x86_64 aarch64 armv7h)
license=('MIT')
depends=(
  bubblewrap
  glibc
  libbsd
  libglvnd
  libunwind
)
makedepends=(
  git
  elfutils
  mesa
  meson
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git/")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"

  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  meson subprojects download --sourcedir="${_pkgname}"
}

build() {
  # mold 3.0.0 rejects negative --defsym values, but bionic uses
  # -Wl,--defsym,__fe_dfl_env=-1 in its meson.build.
  # Workaround for https://github.com/rui314/mold/issues/1792
  # Remove this once mold accepts negative values.
  if [[ " $LDFLAGS " == *" -fuse-ld=mold "* ]]; then
    LDFLAGS+=" -fuse-ld=bfd"
  fi

  arch-meson "${_pkgname}" build
  meson compile -C build
}

# check() {
#   meson test --no-rebuild --print-errorlogs -C build
# }

package() {
  meson install --no-rebuild -C build --destdir "${pkgdir}"
}
