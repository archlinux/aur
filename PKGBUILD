# Maintainer: Tom Davenport <1926694+tomdavenport@users.noreply.github.com>
pkgname=bloodmail-bin
pkgver=1.6.1
pkgrel=1
pkgdesc='Local-first desktop email and calendar client (official Linux binary)'
arch=('x86_64')
url='https://bloodmail.dipxsy.app/'
license=('LicenseRef-Bloodmail')
depends=('glibc' 'libssl.so=3-64' 'libcrypto.so=3-64' 'libnghttp2' 'zlib' 'libxrandr' 'fontconfig' 'harfbuzz'
         'libx11' 'libxrender' 'libxext' 'libxft' 'libsecret' 'zenity' 'xdg-utils' 'ca-certificates')
optdepends=('gnome-keyring: Secret Service provider for credential storage'
            'xorg-xwayland: run on Wayland' 'libpulse: audio feedback')
provides=("bloodmail=$pkgver")
conflicts=('bloodmail')
options=('!strip' '!debug')
source=("Bloodmail-$pkgver.zip::https://github.com/DeepanshuMishraa/bloodmail/releases/download/v$pkgver/Bloodmail-linux-x86_64.zip")
sha256sums=('695ade9a4e3e239a383989eb2b8d3b1c39027ec4648dd368dea6dfa18585ef32')

package() {
  cd Bloodmail
  install -Dm755 bloodmail "$pkgdir/usr/bin/bloodmail"
  install -Dm644 bloodmail.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 bloodmail.png -t "$pkgdir/usr/share/icons/hicolor/256x256/apps"
  install -Dm644 *-LICENSE *-OFL.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
