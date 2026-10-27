# Maintainer: Tymon3310 <aur@tymon3310.dev>
pkgname=keychron-assist-linux-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Unofficial Linux port of Keychron Assistant: share keyboard and mouse with Windows/macOS PCs, send files"
arch=("x86_64")
url="https://github.com/Tymon3310/keychron-assist-linux"
license=('GPL-3.0-or-later')
provides=('keychron-assist-linux')
conflicts=('keychron-assist-linux')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'hicolor-icon-theme')
install=keychron-assist-linux.install
options=('!strip' '!debug')
source=("keychron-assist-linux-${pkgver}.deb::https://github.com/Tymon3310/keychron-assist-linux/releases/download/v${pkgver}/keychron-assist-linux_${pkgver}_amd64.deb")
noextract=("keychron-assist-linux-${pkgver}.deb")
sha256sums=('d1a2699f5bfaf5593abaaf312f85ac938177e7871514180cd1a84cf3f1f24df1')

package() {
  bsdtar -xOf "keychron-assist-linux-${pkgver}.deb" 'data.tar*' | bsdtar -xf - -C "$pkgdir"
  chmod 755 "$pkgdir/usr" "$pkgdir/usr/bin" "$pkgdir/usr/share" "$pkgdir/usr/lib"
}
