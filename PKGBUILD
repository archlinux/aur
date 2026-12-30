# Maintainer: Aleksey Smirnov <debugger94 at gmail dot com>

_appname=throne
pkgname=$_appname-bin
pkgver=1.5.0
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
conflicts=(throne{,-git,-sysqt-bin} nekoray-mahdi-zarei-bin)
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
sha256sums_x86_64=('cf4cd06f018dab9ca890835ea5653042fe68e8c8c54aa73879627d0663552bdd')
sha256sums_aarch64=('09f6b0466fa217aa4d33b01504965a520036a31bff3215f1cd98fe89fc8a5952')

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

