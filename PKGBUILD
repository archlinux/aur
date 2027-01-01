# Maintainer: ALi3naTEd0 <https://github.com/ALi3naTEd0>
# The program as MiSalaTV's release built it. Written by packaging/aur/make.sh
# and sent to the AUR by the release workflow.
pkgname=misalatv-bin
pkgver=0.1.0beta.11
pkgrel=1
pkgdesc="Your TV watch history, kept by itself: follows your TVs and sends what you watch to Trakt and Simkl"
arch=('x86_64' 'aarch64')
url="https://github.com/ALi3naTEd0/misalatv"
license=('MIT')
depends=('sh' 'hicolor-icon-theme')
optdepends=('xdg-utils: open the dashboard from the app menu'
            'chromium: sign in to Netflix and Prime Video (or Chrome, Edge, Brave)')
provides=('misalatv')
conflicts=('misalatv')
options=('!strip' '!debug')
install=misalatv.install
_ver=0.1.0-beta.11
source_x86_64=("$url/releases/download/v${_ver}/misalatv_${_ver}_linux_amd64.tar.gz")
source_aarch64=("$url/releases/download/v${_ver}/misalatv_${_ver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7c601cea2bcd3dc947da28153c11bf0dbcadd3e7d356b2699923d74faeeaa654')
sha256sums_aarch64=('db4d9fa0b28a5b116079a153a4b11918ae5ffff66510832c82f0625179436b66')

package() {
  cd "misalatv_${_ver}_linux_"*/
  install -Dm755 misalatv "$pkgdir/usr/bin/misalatv"
  install -Dm755 linux/misalatv-open "$pkgdir/usr/bin/misalatv-open"
  install -Dm644 linux/misalatv.service "$pkgdir/usr/lib/systemd/user/misalatv.service"
  install -Dm644 linux/misalatv.desktop "$pkgdir/usr/share/applications/misalatv.desktop"
  install -Dm644 linux/misalatv.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/misalatv.png"
  install -Dm644 linux/misalatv.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/misalatv.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 config.example.toml "$pkgdir/usr/share/doc/$pkgname/config.example.toml"
}
