# Maintainer: Gotigin Software & Hardware Private Limited <support at gotigin dot com>
# scripts/linux/publish_aur.sh of the app's repository fills in the version and the checksum.

pkgname=ghalbol-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='GhalBol messenger with encrypted voice, video and text'
arch=('x86_64')
url='https://ghalbol.com'
license=('MIT' 'Apache-2.0')
depends=(
  'alsa-lib'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libpulse'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'openssl'
  'wayland'
  'xdg-utils'
  'desktop-file-utils'
  'hicolor-icon-theme'
)
provides=('ghalbol')
conflicts=('ghalbol')
options=('!strip' '!debug')
_file="ghalbol-$pkgver.pkg.tar.zst"
source=("$_file::https://github.com/gotigin/ghalbol/releases/download/v$pkgver/ghalbol-linux-x64.pkg.tar.zst")
noextract=("$_file")
sha256sums=('45b73e64c972afee97a3147ccd09d92e397141d82225f1a879579085351aa585')

package() {
  bsdtar -xf "$_file" -C "$pkgdir" usr
}
