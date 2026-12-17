# Maintainer: shbernal <shbernal.01@gmail.com>
# Contributor: gongsearch <66825717+gongsearch@users.noreply.github.com>
# Issues and fixes: https://github.com/shbernal/aur-packages

pkgname=ksipphone
pkgver=1.1.5
pkgrel=1
pkgdesc='A small SIP phone for KDE Plasma (baresip front end)'
arch=('x86_64' 'aarch64')
url='https://github.com/gongsearch/ksipphone'
license=('MIT')
depends=('baresip' 'qt6-base' 'qt6-multimedia' 'qtkeychain-qt6' 'ki18n' 'kcoreaddons'
         'kglobalaccel' 'knotifications' 'kpeople' 'kstatusnotifieritem' 'libldap')
makedepends=('cmake' 'ninja' 'extra-cmake-modules')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7197510df107346b78ce6d43fd5a62edb54c5f7d3ab0f22087c63cd7e1c123a3')

build() {
  cmake -S "${pkgname}-${pkgver}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_DISABLE_FIND_PACKAGE_KF6Wallet=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "${pkgname}-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
