# Maintainer: Oleg Kishinskiy <threew82@gmail.com>

pkgname=classicuo-launcher-bin
pkgver=0.1.0.20261008
pkgrel=1
pkgdesc="Launcher for ClassicUO, an open-source Ultima Online client (prebuilt binary)"
arch=('x86_64')
url="https://www.classicuo.org/"
license=('BSD-2-Clause')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'glib2' 'glibc' 'gcc-libs' 'xdg-utils')
provides=('classicuo-launcher')
conflicts=('classicuo-launcher')
options=('!strip' '!debug')

# Upstream publishes this launcher as a rolling "release" build, so pkgver is
# <app version>.<date of the pinned commit>. Bump both _commit and pkgver when
# ClassicUO publishes a new linux-x64 binary in the deploy repository.
_commit='b92b75b15506f0403ed4b92b60e26a8362254417'

source=("ClassicUOLauncher::https://raw.githubusercontent.com/ClassicUO/deploy/${_commit}/launcher/linux-x64/ClassicUOLauncher"
        "classicuo-launcher.desktop"
        "classicuo-launcher.png")
sha256sums=('2c17ae329001209079056deb3f4d2eda55148ebc31bf89809b6766d5faf3226d'
            'e7c5c9e9ca854095ab685293e51032df47468ef119ec0b2b269a83a1bbe5d0ac'
            '44284cd54392e3e19002b95ac44d5dd62bd3d3fa5952c9cd9119914fd2e9afc4')

package() {
  install -Dm755 "${srcdir}/ClassicUOLauncher" "${pkgdir}/usr/lib/classicuo-launcher/ClassicUOLauncher"

  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/classicuo-launcher/ClassicUOLauncher" "${pkgdir}/usr/bin/classicuo-launcher"

  install -Dm644 "${srcdir}/classicuo-launcher.desktop" \
    "${pkgdir}/usr/share/applications/classicuo-launcher.desktop"
  install -Dm644 "${srcdir}/classicuo-launcher.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/classicuo-launcher.png"
}
