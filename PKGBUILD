# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributpr: librewish <librewish@gmail.com>
# Contributor: Chih-Hsuan Yen <yan12125@gmail.com>

pkgname=lxqt_wallet-git
_pkgname="${pkgname%-git}"
pkgver=4.1.0.r0.g10c8eeb
pkgrel=1
pkgdesc='Secure information storage for LXQt'
arch=(x86_64)
url='https://github.com/lxqt/lxqt_wallet'
license=('BSD-2-Clause')
depends=(
  glib2
  libglvnd
  glibc     # libc.so.6
  libgcc    # libgcc_s.so.1
  libgcrypt # libgcrypt.so.20
  libstdc++ # libstdc++.so.6
  qt6-base  # libQt6Core.so.6, libQt6Gui.so.6, libQt6Widgets.so.6
)
makedepends=(
  cmake
  git
  kwallet
  libsecret
  qt6-tools
  vulkan-headers
)
optdepends=(
  'libsecret: support for Gnome libsecret password storage' # libsecret-1.so.0
  'kwallet: support for KDE wallet storage'                 # libKF6Wallet.so.6
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"

  git describe --long --tag 2> /dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
  cd "${_pkgname}"

  cmake -S . -B build \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -DCMAKE_BUILD_TYPE='None' \
    -DNOSECRETSUPPORT=false \
    -DNOKDESUPPORT=false \
    -DCMAKE_INSTALL_LIBDIR='lib' \
    -Wno-author
  cmake --build build
}

package() {
  cd "${_pkgname}"

  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
