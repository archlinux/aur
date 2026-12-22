# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
pkgname=nexus-virt-desktop-ui
pkgver=0.2.0
pkgrel=1
pkgdesc='Desktop Qt Quick UI and Omarchy shell bar widget for Nexus clusters'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Nexus'
license=('Apache-2.0')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland')
makedepends=('qt6-tools')
optdepends=('nexus-virt: local Nexus daemon if managing localhost')
install=nexus-virt-desktop-ui.install
source=("${url}/archive/refs/tags/desktop-v${pkgver}.tar.gz")
sha256sums=('2d13c9787a6321d8ae49fbf136bb9223a8e06abb643d03a3e6313ae852d81937')

build() {
    cd "Nexus-desktop-v${pkgver}/desktop"
    mkdir -p build
    printf '#pragma once\n#define NEXUS_DESKTOP_VERSION "%s"\n' "${pkgver}" > build/version.h
    (cd build && qmake6 ../nexus-desktop.pro && make -j"$(nproc)")
}

package() {
    cd "Nexus-desktop-v${pkgver}/desktop"
    install -Dm755 build/app/nexus-desktop "${pkgdir}/usr/bin/nexus-desktop"
    install -Dm644 share/nexus-desktop.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/nexus-desktop.svg"
    install -Dm644 share/nexus-desktop.desktop "${pkgdir}/usr/share/applications/nexus-desktop.desktop"
    install -Dm644 -t "${pkgdir}/usr/share/nexus-virt-desktop-ui/omarchy-plugin" \
        omarchy-plugin/manifest.json omarchy-plugin/Model.js omarchy-plugin/Panel.qml
    install -Dm644 -t "${pkgdir}/usr/share/nexus-virt-desktop-ui/omarchy-plugin/i18n" \
        omarchy-plugin/i18n/*.json
    install -Dm644 ../LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
