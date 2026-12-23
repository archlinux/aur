# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=rustmius-bin
pkgver=3.4.0
pkgrel=1
pkgdesc="Fast, native, open-source SSH client and host manager for Linux (precompiled binary)"
url="https://github.com/Cleboost/Rustmius"
arch=("x86_64")
depends=("libxkbcommon" "wayland" "libglvnd" "libx11" "libxcursor" "libxrandr" "libxi")
provides=("rustmius")
conflicts=("rustmius")
license=("AGPL-3.0-or-later")

source=("org.rustmius.Rustmius.desktop::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/heads/master/packages/org.rustmius.Rustmius.desktop" "rustmius.png::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/heads/master/packages/rustmius.png" "LICENSE::https://raw.githubusercontent.com/Cleboost/Rustmius/refs/heads/master/LICENSE" "rustmius-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/rustmius-x86_64")
sha256sums=('33eb9fe84b05c2112db196c6d1b4ac62fc9ae770bc29271e2917daf91005b126'
            '6a1f903c3ee1229e57774dfe6bf0e41015f8d1e3498b621aa7c05c62253839f0'
            '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
            '2cb2fdc77562eddfc66de91a47f8e19912331e697162ec13aea5336856644a04')

package() {
  install -Dm755 "rustmius-${pkgver}-x86_64" "${pkgdir}/usr/bin/rustmius"
  install -Dm644 "org.rustmius.Rustmius.desktop" "${pkgdir}/usr/share/applications/org.rustmius.Rustmius.desktop"
  install -Dm644 "rustmius.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/rustmius.png"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/rustmius/LICENSE"
}

