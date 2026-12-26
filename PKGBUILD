# Maintainer: Dardrai <26252703+Dardrai@users.noreply.github.com>

pkgname=fennecpace-bin
_pkgname=fennecpace
pkgver=0.5.1
pkgrel=1
pkgdesc='Controls FTMS treadmills over Bluetooth (early development, includes a simulator)'
arch=('x86_64')
url='https://github.com/FennecPace/FennecPace'
license=('GPL-3.0-or-later')
# The UI toolkit loads the wayland, x11 and GL libraries at run time.
depends=('alsa-lib' 'dbus' 'fontconfig' 'glibc' 'hicolor-icon-theme'
         'libgcc' 'libglvnd' 'libstdc++' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11'
         'libxrender' 'wayland')
optdepends=('bluez: Bluetooth treadmill connection and the foot pod (send speed to a watch)'
            'speech-dispatcher: voice cues when the built-in voice cannot speak (spd-say)'
            'espeak-ng: voice cues when the built-in voice cannot speak, without speech-dispatcher')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
# The project's own release package; makepkg unpacks it.
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-1-$CARCH.pkg.tar.zst")
sha256sums=('c11e1864427ec24d6c120b01cd1d6a9b524186335114fa0d165cfd21391033be')

package() {
  cp -r --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
