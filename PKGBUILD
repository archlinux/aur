# Maintainer: nuggocto <aur@sshmoi.com>
pkgname=bobine-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Offline-first desktop media player written in Blood (x86-64-v3)"
arch=('x86_64')
url="https://bobine.dev"
license=('Apache-2.0' 'LGPL-2.1-or-later' 'MIT' 'BSD-2-Clause' 'BSD-3-Clause')
depends=(
    'alsa-lib'
    'dav1d'
    'fontconfig'
    'freetype2'
    'glibc'
    'harfbuzz'
    'libdrm'
    'libva'
    'libxcb'
    'libxkbcommon'
    'opus'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
optdepends=(
    'dbus: MPRIS2 desktop media controls'
    'mesa: software Vulkan fallback and Intel/AMD drivers'
    'intel-media-driver: optional VA-API hardware video decoding on Intel GPUs'
    'libva-mesa-driver: optional VA-API hardware video decoding on AMD GPUs'
)
provides=('bobine')
conflicts=('bobine')
options=('!strip' '!debug')
source_x86_64=("bobine-${pkgver}-linux-${CARCH}.tar.gz::https://github.com/nuggocto/bobine/releases/download/v${pkgver}/bobine-${pkgver}-linux-${CARCH}.tar.gz")
sha256sums_x86_64=('8a913debd722c27dd80cf6c1d5834156d51a7c9897855af8f293a19b75cf5ddf')

package() {
    local src="${srcdir}/bobine-${pkgver}-linux-${CARCH}"

    install -Dm755 "${src}/bin/bobine" "${pkgdir}/opt/bobine/bin/bobine"
    install -d "${pkgdir}/opt/bobine/lib"
    cp -a "${src}/lib/." "${pkgdir}/opt/bobine/lib/"

    # Keep /proc/self/exe pointing at /opt/bobine/bin/bobine so $ORIGIN/../lib
    # and FFmpeg auto-discovery resolve cleanly inside /opt/bobine/lib.
    install -d "${pkgdir}/usr/bin"
    ln -s "/opt/bobine/bin/bobine" "${pkgdir}/usr/bin/bobine"

    install -Dm644 "${src}/share/applications/bobine.desktop" \
        "${pkgdir}/usr/share/applications/bobine.desktop"

    if [[ -d "${src}/share/icons" ]]; then
        install -d "${pkgdir}/usr/share/icons"
        cp -a "${src}/share/icons/." "${pkgdir}/usr/share/icons/"
    fi

    install -Dm644 "${src}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${src}/THIRD-PARTY-NOTICES.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
    install -Dm644 "${src}/share/licenses/bobine/blood/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/blood/LICENSE"
    install -Dm644 "${src}/share/licenses/bobine/blood/THIRD-PARTY-NOTICES.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/blood/THIRD-PARTY-NOTICES.md"
    install -Dm644 "${src}/share/licenses/bobine/blood/UNICODE-LICENSE.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/blood/UNICODE-LICENSE.txt"
    install -Dm644 "${src}/share/licenses/bobine/COPYING.LGPLv2.1" \
        "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.LGPLv2.1"
    install -Dm644 "${src}/share/licenses/bobine/dav1d/COPYING" \
        "${pkgdir}/usr/share/licenses/${pkgname}/dav1d-COPYING"
    install -Dm644 "${src}/share/licenses/bobine/opus/COPYING" \
        "${pkgdir}/usr/share/licenses/${pkgname}/opus-COPYING"
    install -Dm644 "${src}/share/licenses/bobine/libva/COPYING" \
        "${pkgdir}/usr/share/licenses/${pkgname}/libva-COPYING"
    install -Dm644 "${src}/share/licenses/bobine/libdrm/COPYING" \
        "${pkgdir}/usr/share/licenses/${pkgname}/libdrm-COPYING"

    install -Dm644 "${src}/share/licenses/bobine/README.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${src}/share/licenses/bobine/CHANGELOG.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
    install -Dm644 "${src}/share/licenses/bobine/COMPATIBILITY.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/COMPATIBILITY.md"
    install -d "${pkgdir}/usr/share/doc/${pkgname}/lgpl-source"
    cp -a "${src}/lgpl-source/." "${pkgdir}/usr/share/doc/${pkgname}/lgpl-source/"
}
