# Maintainer: robertfoster
pkgname=xdg-desktop-portal-gpui-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='An xdg-desktop-portal backend with GPUI dialogs: app chooser, notifications, inhibit, screen capture, printing and more, without GTK or Qt'
arch=(aarch64 x86_64)
url=https://github.com/M0Rf30/xdg-desktop-portal-gpui
license=('MIT OR Apache-2.0')
provides=("${pkgname%%-git}" xdg-desktop-portal-impl)
conflicts=("${pkgname%%-git}")
depends=(
  fontconfig
  glibc
  libgcc
  libxcb
  libxkbcommon
  libxkbcommon-x11
  vulkan-driver
  vulkan-icd-loader
  wayland
  xdg-desktop-portal
)
makedepends=(
  cargo
  clang
  git
  just
)
optdepends=('cups: printing')
source=("${pkgname%%-git}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%%-git}"
  local _tag
  if _tag=$(git describe --long --tags 2>/dev/null); then
    printf '%s' "$_tag" | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '0.1.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

prepare() {
  cd "${pkgname%%-git}"
  cargo fetch --locked
}

build() {
  cd "${pkgname%%-git}"
  just build-release --frozen
}

package() {
  cd "${pkgname%%-git}"
  just rootdir="${pkgdir}" install
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
