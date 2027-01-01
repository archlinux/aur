# Maintainer: Aleksey Smirnov <debugger94 at gmail dot com>

_appname=throne
pkgname=$_appname-bin
pkgver=1.5.1
pkgrel=1
pkgdesc='Cross-platform GUI proxy utility (Empowered by sing-box)'
arch=(x86_64 aarch64)
url='https://throneproj.github.io'
license=(GPL-3.0-only)
optdepends=(
  'xcb-util-image: X11 image support'
  'xcb-util-keysyms: X11 keyboard keysym support'
  'xcb-util-renderutil: X11 rendering support'
  'xcb-util-wm: X11 window manager interaction support'
)
conflicts=(throne{,-git,-sysqt-bin} thronectl{,-git,-bin} nekoray-mahdi-zarei-bin)
backup=(etc/throne/{throne,web}.env)
options=(!debug)
install=$_appname.install
_appver=${pkgver/[a-z]/-&}
_dlurl='https://github.com/throneproj/Throne/releases/download'
source=(Throne.{desktop,sh})
source_x86_64=($_appname-$_appver-x86_64.deb::$_dlurl/$_appver/Throne-$_appver-debian-amd64.deb)
source_aarch64=($_appname-$_appver-aarch64.deb::$_dlurl/$_appver/Throne-$_appver-debian-arm64.deb)
sha256sums=('1d7019ed30127fb3c7219016ed9e08bdc4809c65af13d2b02e59eed87a69082d'
            '91adcc748f6e80b4030baeb1f4a5a5271f503cdf2cbea22733dfb297cd171f61')
sha256sums_x86_64=('7848dbc13e10dd50f1bcc187b3235d82d23a43d3c6858ec11dc7f605c3f3a6dd')
sha256sums_aarch64=('1d04f9cbb4486c104ffdcc6207e5a9e0caa47221a91f3fdf843f0cb0b15f27ff')

prepare() {
  rm -rf Throne && mkdir $_ && bsdtar -xf data.tar.xz -C $_
  rm {control,data}.tar.xz debian-binary Throne/opt/Throne/updater
  mv Throne/opt/Throne/Throne.png Throne/
}

package() {
  cp -a Throne/{opt,usr,etc} "$pkgdir"/

  install -Dm755 Throne.sh         -T "$pkgdir"/usr/bin/throne
  install -Dm644 Throne.desktop    -t "$pkgdir"/usr/share/applications/
  install -Dm644 Throne/Throne.png -t "$pkgdir"/usr/share/icons/hicolor/512x512/apps/
}

