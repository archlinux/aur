# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=psst-bin
pkgver=2026.12.24_47c81ac
pkgrel=1
pkgdesc="Fast and multi-platform Spotify client with native GUI (precompiled binary)"
url="https://github.com/jpochyla/psst"
arch=("x86_64")
depends=("gtk3" "alsa-lib" "openssl")
provides=("psst")
conflicts=("psst" "psst-git")
license=("MIT")

source=("psst-${pkgver}::${url}/releases/download/rolling/psst-linux-x86_64" "psst.desktop::https://raw.githubusercontent.com/jpochyla/psst/refs/heads/main/.pkg/psst.desktop" "psst.png::https://raw.githubusercontent.com/jpochyla/psst/main/psst-gui/assets/logo_512.png")
sha256sums=('2c0ba36af899ce0b90cedfea3f5c27d938146a7dbf76568ee75953239b673822'
            '97db77e7f8b602f3d9ef5cb79703594a1549fa664f4240bebfa60dc21731e153'
            'da79acff7d35ef5c51ee6a516c852a4ad75e84ba83d3a0fbe789d677e627ebaf')

package() {
  install -Dm755 "psst-${pkgver}" "${pkgdir}/usr/bin/psst"
  ln -s psst "${pkgdir}/usr/bin/psst-gui"
  install -Dm644 psst.desktop "${pkgdir}/usr/share/applications/psst.desktop"
  install -Dm644 psst.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/psst.png"
}

