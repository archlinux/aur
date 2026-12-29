# Maintainer: Thecloudff7 <https://github.com/thecloudff7>

pkgname=ferrite-launcher-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Launcher de Minecraft: Java Edition hecho en Rust, con modpacks de Modrinth y CurseForge"
arch=('x86_64')
url="https://github.com/thecloudff7/ferrite-launcher"
license=('MIT')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup3'
  'webkit2gtk-4.1'
  'xdg-utils'
)
optdepends=(
  'libxxf86vm: Minecraft 1.12.2 y anteriores'
  'xorg-xrandr: Minecraft 1.12.2 y anteriores'
)
provides=('ferrite-launcher')
conflicts=('ferrite-launcher')
options=('!strip' '!debug')
source=(
  "ferrite-launcher-$pkgver.deb::$url/releases/download/v$pkgver/Ferrite_Launcher_${pkgver}_amd64.deb"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/thecloudff7/ferrite-launcher/v$pkgver/LICENSE"
  'ferrite-launcher.sh'
  'ferrite-launcher.desktop'
)
noextract=("ferrite-launcher-$pkgver.deb")
sha256sums=('aa390c45bee9b4be4238080b6ffa335d8b4c76c5e9a7f830abaee30a85919110'
            'd3758c6f242dcee3f3fea66ffc16a5232d919884fc2b75ae919729bde4d8f976'
            'bdf0c25e53dce43a7210a7953a6609a9a0691c77b57a3b8c3985c3928259634a'
            '5d5495810a34e940704c7e31358bc8a1a96fab318ac9246bbe41799da2505e40')

prepare() {
  mkdir -p deb
  bsdtar -xOf "ferrite-launcher-$pkgver.deb" 'data.tar.*' | bsdtar -xf - -C deb
}

package() {
  install -Dm755 deb/usr/bin/launcher "$pkgdir/usr/lib/ferrite-launcher/ferrite-launcher"
  install -Dm755 ferrite-launcher.sh "$pkgdir/usr/bin/ferrite-launcher"
  install -Dm644 ferrite-launcher.desktop "$pkgdir/usr/share/applications/ferrite-launcher.desktop"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  local icons=deb/usr/share/icons/hicolor
  install -Dm644 "$icons/32x32/apps/launcher.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/ferrite-launcher.png"
  install -Dm644 "$icons/128x128/apps/launcher.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/ferrite-launcher.png"
  install -Dm644 "$icons/256x256@2/apps/launcher.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/ferrite-launcher.png"
}
