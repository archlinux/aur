# Maintainer: ALi3naTEd0 <https://github.com/ALi3naTEd0>
# The program as MiSalaTV's release built it. Written by packaging/aur/make.sh
# and sent to the AUR by the release workflow.
pkgname=misalatv-bin
pkgver=0.1.0beta.10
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
_ver=0.1.0-beta.10
source_x86_64=("$url/releases/download/v${_ver}/misalatv_${_ver}_linux_amd64.tar.gz")
source_aarch64=("$url/releases/download/v${_ver}/misalatv_${_ver}_linux_arm64.tar.gz")
sha256sums_x86_64=('af9d8bf66d169c18604bdaa193d39dd791e0fa5672d4ef9040917a14df5efe3b')
sha256sums_aarch64=('4481d8918337060ca1eb26a4ace897f013ead96b1a9d06b4b7d987a920169a1e')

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
