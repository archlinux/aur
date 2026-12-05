# Maintainer: shbernal <shbernal.01@gmail.com>
# Contributor: gongsearch <66825717+gongsearch@users.noreply.github.com>
# Issues and fixes: https://github.com/shbernal/aur-packages

pkgname=ksipphone
pkgver=1.1.4
pkgrel=1
pkgdesc='A small SIP phone for KDE Plasma (baresip front end)'
arch=('x86_64' 'aarch64')
url='https://github.com/gongsearch/ksipphone'
license=('MIT')
depends=('baresip' 'qt6-base' 'qt6-multimedia' 'qtkeychain-qt6' 'ki18n' 'kcoreaddons'
         'kglobalaccel' 'knotifications' 'kpeople' 'kstatusnotifieritem' 'libldap')
makedepends=('cmake' 'ninja' 'extra-cmake-modules')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c1a4aeeed801fc14ba0aa5e8fee603a97ee57ac3bba498fdfaace817fcebdc9a')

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
