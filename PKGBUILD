# Maintainer: Oleg Kishinskiy <threew82@gmail.com>

pkgname=classicuo-launcher-bin
pkgver=0.1.0.20261008
pkgrel=2
pkgdesc="Launcher for ClassicUO, an open-source Ultima Online client (prebuilt binary)"
arch=('x86_64')
url="https://www.classicuo.org/"
license=('BSD-2-Clause')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'glib2' 'xdg-utils')
options=('!strip' '!debug')

# Upstream publishes this launcher as a rolling "release" build, so pkgver is
# <app version>.<date of the pinned commit>. Bump both _commit and pkgver when
# ClassicUO publishes a new linux-x64 binary in the deploy repository.
_commit='b92b75b15506f0403ed4b92b60e26a8362254417'

source=("ClassicUOLauncher::https://raw.githubusercontent.com/ClassicUO/deploy/${_commit}/launcher/linux-x64/ClassicUOLauncher"
        "classicuo-launcher.sh"
        "classicuo-launcher.desktop"
        "classicuo-launcher.png")
sha256sums=('2c17ae329001209079056deb3f4d2eda55148ebc31bf89809b6766d5faf3226d'
            '8478ec5581827675c55d07e541ed31aa291134f0d9d6671bf44be73b81a6d6ae'
            'e7c5c9e9ca854095ab685293e51032df47468ef119ec0b2b269a83a1bbe5d0ac'
            '44284cd54392e3e19002b95ac44d5dd62bd3d3fa5952c9cd9119914fd2e9afc4')

package() {
  install -Dm755 "${srcdir}/ClassicUOLauncher" "${pkgdir}/usr/lib/classicuo-launcher/ClassicUOLauncher"

  # The launcher's updater writes the game client next to its own executable.
  # Run a per-user copy from a writable directory via this wrapper.
  install -Dm755 "${srcdir}/classicuo-launcher.sh" "${pkgdir}/usr/bin/classicuo-launcher"

  install -Dm644 "${srcdir}/classicuo-launcher.desktop" \
    "${pkgdir}/usr/share/applications/classicuo-launcher.desktop"
  install -Dm644 "${srcdir}/classicuo-launcher.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/classicuo-launcher.png"
}
