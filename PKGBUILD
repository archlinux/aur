# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: Faerbit <faerbit@gmail.com>

pkgname=lxqt_wallet
_pkgname="${pkgname//_/-}"
pkgver=4.1.0
pkgrel=2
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
  libsecret # libsecret-1.so.0
  libstdc++ # libstdc++.so.6
  qt6-base  # libQt6Core.so.6, libQt6Gui.so.6, libQt6Widgets.so.6
)
makedepends=(
  cmake
  kwallet
  libsecret
  qt6-tools
)
optdepends=(
  'libsecret: support for Gnome libsecret password storage' # libsecret-1.so.0
  'kwallet: support for KDE wallet storage'                 # libKF6Wallet.so.6
)
source=("https://github.com/mhogomchungu/lxqt_wallet/releases/download/${pkgver}/${_pkgname}-${pkgver}.tar.xz")
sha256sums=('526556966d5b7944e0fb41d55474780d47518eb51a0966bbc841ee10dccfa407')

build() {
  cd "${_pkgname}-${pkgver}"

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
  cd "${_pkgname}-${pkgver}"

  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 'LICENSE' "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
