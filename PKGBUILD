# SPDX-License-Identifier: MIT
# Maintainer: NetworkManager-AmneziaWG-KDE contributors
#
# AUR-пакет для релизов GitHub (теги vX.Y.Z).
# Исходники скачиваются из архива тега; pkgver и sha256sums обновляются
# workflow .github/workflows/release.yml при публикации тега.
# Для локальной проверки:
#   cd packaging/aur
#   makepkg --printsrcinfo > .SRCINFO
#   makepkg --nodeps
# (sha256sums='SKIP' в репозитории — заполняется релизным workflow).

pkgname=networkmanager-amneziawg-kde
pkgver=0.1.0
pkgrel=1
pkgdesc="AmneziaWG VPN integration for NetworkManager: backend service and KDE Plasma UI plugin"
arch=('x86_64')
url="https://github.com/ivlev-dev/NetworkManager-AmneziaWG-KDE"
license=('MIT')
depends=(
    'networkmanager'
    'libnm'
    'glib2'
    'plasma-nm'
    'qt6-base'
    'kcoreaddons'
    'ki18n'
    'kwidgetsaddons'
    'kcolorscheme'
    'networkmanager-qt'
    'amneziawg-dkms'
    'amneziawg-tools'
)
makedepends=(
    'cmake'
    'ninja'
    'gcc'
    'pkgconf'
    'gettext'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0b129c35db673d6675bd0e35959de0d01a70b06e649758531e46df69606a95e1')

build() {
    cd "${srcdir}/NetworkManager-AmneziaWG-KDE-${pkgver}"
    cmake -S . -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    cd "${srcdir}/NetworkManager-AmneziaWG-KDE-${pkgver}"
    DESTDIR="${pkgdir}" cmake --install build --prefix /usr
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
