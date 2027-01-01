# Maintainer: Tom Davenport <1926694+tomdavenport@users.noreply.github.com>
pkgname=bloodmail-bin
pkgver=1.0.6
pkgrel=1
pkgdesc='Local-first desktop email and calendar client (official Linux binary)'
arch=('x86_64')
url='https://bloodmail.dipxsy.app/'
license=('LicenseRef-Bloodmail')
depends=('glibc' 'openssl' 'libnghttp2' 'zlib' 'libsodium-1.0.18' 'mbedtls2'
         'libx11' 'libxrender' 'libxext' 'libxft' 'libsecret' 'xdg-utils' 'ca-certificates')
optdepends=('gnome-keyring: Secret Service provider for credential storage'
            'xorg-xwayland: run on Wayland' 'libpulse: audio feedback')
provides=("bloodmail=$pkgver")
conflicts=('bloodmail')
options=('!strip' '!debug')
source=("Bloodmail-$pkgver.zip::https://github.com/DeepanshuMishraa/bloodmail/releases/download/v$pkgver/Bloodmail-linux-x86_64.zip")
sha256sums=('d5ccd3e9e31e332fef399456e6c30aee355e0311c222c2abbae5c369382ca1e7')

package() {
  cd Bloodmail
  install -Dm755 bloodmail "$pkgdir/usr/bin/bloodmail"
  install -Dm644 bloodmail.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 bloodmail.png -t "$pkgdir/usr/share/icons/hicolor/256x256/apps"
  install -Dm644 *-LICENSE *-OFL.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
