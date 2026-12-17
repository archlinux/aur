# Maintainer: Snoopey
pkgname=wispr-flow-bin
pkgver=1.6.1878
pkgrel=1
pkgdesc='Voice dictation and meeting notes from the official Wispr Flow Linux release'
arch=('x86_64')
url='https://wisprflow.ai'
license=('LicenseRef-proprietary')
depends=('alsa-lib' 'fuse3' 'gtk3' 'hicolor-icon-theme' 'libcups' 'libpipewire' 'libpulse' 'libxkbcommon'
         'mesa' 'nss' 'xdg-desktop-portal' 'xdg-utils')
makedepends=('7zip')
checkdepends=('desktop-file-utils')
optdepends=('xorg-xwayland: run Flow on Wayland'
            'wl-clipboard: paste on Wayland outside GNOME, KDE, Pantheon and Budgie'
            'wtype: paste on Wayland outside GNOME, KDE, Pantheon and Budgie')
provides=("wispr-flow=$pkgver")
conflicts=('wispr-flow' 'wispr-flow-appimage' 'wispr-flow-hyprland')
options=('!strip' '!debug')
_image="WisprFlow-$pkgver-x64.AppImage"
source=("https://dl.wisprflow.com/wispr-flow/linux/x64/$_image")
noextract=("$_image")
sha256sums=('c0c9ec697ca0ab9975cea819162b04b913e10b628641290ffca66890242b7e34')

prepare() {
  7z e -y "$_image" ai.wispr.Flow.desktop usr/share/icons/hicolor/512x512/apps/wispr-flow.png
  sed -i 's|^Exec=AppRun |Exec=/usr/bin/wispr-flow |' ai.wispr.Flow.desktop
}

check() {
  desktop-file-validate ai.wispr.Flow.desktop
  grep -Fxq "X-AppImage-Version=$pkgver" ai.wispr.Flow.desktop
  grep -Fxq 'Exec=/usr/bin/wispr-flow %u' ai.wispr.Flow.desktop
  grep -Fxq 'MimeType=x-scheme-handler/wispr-flow;' ai.wispr.Flow.desktop
  test -s wispr-flow.png
}

package() {
  install -Dm755 "$_image" "$pkgdir/usr/lib/wispr-flow/WisprFlow.AppImage"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/wispr-flow/WisprFlow.AppImage "$pkgdir/usr/bin/wispr-flow"
  # The helper creates a hidden ai.wispr.Flow.desktop in the user profile on first launch.
  install -Dm644 ai.wispr.Flow.desktop "$pkgdir/usr/share/applications/wispr-flow.desktop"
  install -Dm644 wispr-flow.png -t "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  echo "Wispr Flow Terms of Service: https://wisprflow.ai/terms-of-service" > "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
