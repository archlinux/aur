# Maintainer: Sebastien Kovacs <sebastien.kovacs@martingmbh.de>

pkgname=axe-edit-iii-bin
_pkgname=axe-edit-iii
pkgver=1.15.07
pkgrel=1
pkgdesc="Editor for the Fractal Audio Systems Axe-Fx III"
arch=('x86_64')
url="https://www.fractalaudio.com/axe-fx-iii-edit/"
license=('LicenseRef-Fractal-Audio-EULA')
depends=(
  'alsa-lib'
  'curl'
  'freetype2'
  'gcc-libs'
  'glibc'
  'libx11'
  'libxcursor'
  'libxext'
  'libxinerama'
  'libxrandr'
  'libxrender'
)
optdepends=(
  'libsecret: remember TONE3000 sign-ins in the desktop keyring'
  'xdg-utils: open the browser for TONE3000 sign-in'
  'libxss: screensaver handling'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("https://www.fractalaudio.com/downloads/Axe-Edit-III/linux/v${pkgver//./p}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('de691f4129e0eb4f7f252ac62fb7403fa3d9551c56c91407b9503784b8d8d244')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir"

  # Debian ships the EULA as the copyright file; Arch expects it under licenses/
  install -Dm644 "$pkgdir/usr/share/doc/$_pkgname/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
}
