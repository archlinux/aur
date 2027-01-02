# Maintainer: ryhndastra <ryhndastra@gmail.com>
pkgname=lyra-bin
pkgver=0.2.2
_tag=v0.2.2
pkgrel=1
pkgdesc="Ultra-lightweight desktop YouTube Music client built with Rust and Slint (prebuilt binary)"
arch=('x86_64')
url="https://github.com/ryhndastra/lyra"
license=('MIT')
provides=('lyra')
conflicts=('lyra')
depends=('alsa-lib' 'dbus' 'fontconfig')
optdepends=(
  'webkit2gtk-4.1: Native Google and Spotify sign-in popup (isolated lyra-login helper)'
  'yt-dlp: Fallback stream resolver and offline downloads'
  'ffmpeg: Offline audio muxing and embedded cover art'
  'xdg-desktop-portal: Native Wayland file picker for custom playlist covers'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ryhndastra/lyra/releases/download/v0.2.2/lyra-0.2.2-linux-x86_64.tar.gz")
sha256sums=('fcb1591f3b2b6aeebbb859fe1ee519dc4f7fd9a379d09746a68946e47041de42')

package() {
  cd "${srcdir}/lyra-linux-x86_64"
  install -Dm755 "lyra" "${pkgdir}/usr/bin/lyra"
  install -Dm755 "lyra-login" "${pkgdir}/usr/bin/lyra-login"
  install -Dm644 "lyra.desktop" "${pkgdir}/usr/share/applications/lyra.desktop"
  install -Dm644 "lyra.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lyra.png"
}
