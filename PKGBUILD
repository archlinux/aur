# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=rustmius-bin
pkgver=3.4.2
pkgrel=1
pkgdesc="Fast, native, open-source SSH client and host manager for Linux (precompiled binary)"
url="https://github.com/Cleboost/Rustmius"
arch=("x86_64")
depends=("libxkbcommon" "wayland" "libglvnd" "libx11" "libxcursor" "libxrandr" "libxi")
provides=("rustmius")
conflicts=("rustmius")
license=("AGPL-3.0-or-later")

source=("org.rustmius.Rustmius-${pkgver}.desktop::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/tags/v${pkgver}/packages/org.rustmius.Rustmius.desktop" "rustmius-${pkgver}.png::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/tags/v${pkgver}/packages/rustmius.png" "LICENSE-${pkgver}::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/tags/v${pkgver}/LICENSE" "rustmius-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/rustmius-x86_64")
sha256sums=('33eb9fe84b05c2112db196c6d1b4ac62fc9ae770bc29271e2917daf91005b126'
            '6a1f903c3ee1229e57774dfe6bf0e41015f8d1e3498b621aa7c05c62253839f0'
            '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
            '5ca2f6eec76313029824e93da642ceda396d9c9239bcca661cb01d8c31f23868')

package() {
  install -Dm755 "rustmius-${pkgver}-x86_64" "${pkgdir}/usr/bin/rustmius"
  install -Dm644 "org.rustmius.Rustmius-${pkgver}.desktop" "${pkgdir}/usr/share/applications/org.rustmius.Rustmius.desktop"
  install -Dm644 "rustmius-${pkgver}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/rustmius.png"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/rustmius/LICENSE"
}

