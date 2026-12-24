# Maintainer: lcaohoanq <136492579+lcaohoanq@users.noreply.github.com>
pkgname=fxsound-linux-bin
pkgver=1.6.0
pkgrel=1
pkgdesc='Audio enhancer with a 10-band equalizer and effects for Linux'
arch=('x86_64')
url='https://github.com/Raul909/FXSound_For_Linux'
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'libpulse' 'pulse-native-provider' 'libayatana-appindicator')
provides=("fxsound-linux=$pkgver")
conflicts=('fxsound-linux')
options=('!strip' '!debug')
_deb="fxsound-linux_${pkgver}_amd64.deb"
source=("$url/releases/download/v$pkgver/$_deb" 'LICENSE')
noextract=("$_deb")
sha256sums=('99e8f41a80d3ba85ca45c60a7e0997a99d1351f4bf21437032880af3236db430'
            '8121ad1532df9c3313662d471ba96d12bc86ba9a8bb8089b54e95558ac46908d')

package() {
  bsdtar -xOf "$_deb" 'data.tar.*' | bsdtar --no-same-owner -xf - -C "$pkgdir" usr
  test -x "$pkgdir/usr/bin/fxsound-linux"
  sed -i -e "s/^Categories=.*/Categories=AudioVideo;Audio;Mixer;/" \
         -e "s/^Name=.*/Name=FXSound for Linux/" \
         "$pkgdir/usr/share/applications/fxsound-linux.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
