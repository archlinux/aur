# Maintainer: ryhndastra <ryhndastra@gmail.com>
pkgname=lyra-bin
pkgver=0.1.0
_tag=v0.1.0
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
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ryhndastra/lyra/releases/download/v0.1.0/lyra-0.1.0-linux-x86_64.tar.gz")
sha256sums=('90ff5cfd1769f02e6c8f42a8756882118472ff1aac5f3ffaf85ff80fdbe20a06')

package() {
  cd "${srcdir}/lyra-linux-x86_64"
  install -Dm755 "lyra" "${pkgdir}/usr/bin/lyra"
  install -Dm755 "lyra-login" "${pkgdir}/usr/bin/lyra-login"
  install -Dm644 "lyra.desktop" "${pkgdir}/usr/share/applications/lyra.desktop"
  install -Dm644 "lyra.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lyra.png"
}
