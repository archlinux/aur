# Note: repository is not public yet
pkgname=bakbak-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Offline push-to-talk voice dictation (prebuilt binary)"
arch=('x86_64')
url="https://github.com/pshycodr/bakbak"
license=('GPL-3.0-or-later')
provides=('bakbak')
conflicts=('bakbak')
options=('!strip')
depends=(
  'portaudio'
  'libsndfile'
  'wl-clipboard'
  'xclip'
  'wtype'
  'xdotool'
  'libglvnd'
  'libxkbcommon'
  'libxkbcommon-x11'
  'xcb-util-cursor'
  'xcb-util-wm'
  'xcb-util-keysyms'
  'libxcb'
  'dbus'
  'fontconfig'
  'wayland'
)
install=bakbak.install
source=("bakbak-${pkgver}-linux-x86_64.tar.gz::$url/releases/download/v${pkgver}/bakbak-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('ba626ddd6acfa1ad4dbbdbf9705f9d9b9834c70fc8530af090c20fae3e377e0d')

package() {
  cd "bakbak-${pkgver}-linux-x86_64"
  install -dm755 "$pkgdir/opt/bakbak" "$pkgdir/usr/bin"
  cp -a . "$pkgdir/opt/bakbak/"
  rm -f "$pkgdir/opt/bakbak/bakbak.desktop"
  ln -s "/opt/bakbak/bakbak" "$pkgdir/usr/bin/bakbak"
  install -Dm644 bakbak.desktop "$pkgdir/usr/share/applications/bakbak.desktop"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "assets/icons/logo-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/bakbak.png"
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_NOTICES "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES"
}
