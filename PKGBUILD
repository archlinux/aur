# Maintainer: Eray AYDIN <https://era.yayd.in>

pkgname=homekeeper-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Catches the litterbugs dumping junk in your home folder (release build)"
arch=('x86_64')
url="https://github.com/erayaydin/homekeeper"
license=('MIT')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'libappindicator-gtk3'
  'libsoup3'
  'webkit2gtk-4.1'
)
provides=('homekeeper')
conflicts=('homekeeper')
source=(
  "$pkgname-$pkgver.deb::$url/releases/download/v$pkgver/Homekeeper_${pkgver}_amd64.deb"
  "$pkgname-$pkgver-cli.tar.gz::$url/releases/download/v$pkgver/homekeeper-$pkgver-x86_64-linux.tar.gz"
  "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/erayaydin/homekeeper/v$pkgver/LICENSE"
)
noextract=("$pkgname-$pkgver.deb")
options=('!strip' '!debug')
sha256sums=('0807f879a863a98ac2c72d7cce09cfdbb7898a2afcf1a37b545c48e55468e9b3'
            '291a9cd2dbae32c95d84ec8c1e154f54207da906415eeaec02403f43e3978706'
            'b323b4eb15bc1123c875beed1bcb78736e227880d29e9a35c49e8a27415c6711')

prepare() {
  mkdir -p deb
  bsdtar -xOf "$pkgname-$pkgver.deb" 'data.tar.*' | bsdtar -xf - -C deb
}

package() {
  cp -a deb/usr "$pkgdir/"
  install -Dm755 homekeeper -t "$pkgdir/usr/bin/"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
