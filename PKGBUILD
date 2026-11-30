# Based on upstream packaging/aur/make-pkgbuild.py (MIT).

pkgname=quill-telegram-bin
pkgver=2026.1128.7086
pkgrel=1
pkgdesc="Independent, unofficial Telegram desktop client written in Rust with GPUI and TDLib"
arch=('x86_64' 'aarch64')
url="https://shinycake.github.io/quill/"
license=('MIT' 'LGPL-3.0-only' 'LGPL-2.1-or-later' 'BSL-1.0')
depends=(
  'alsa-lib' 'cairo' 'fontconfig' 'freetype2' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'glibc'
  'gtk3' 'hicolor-icon-theme' 'libpulse' 'libx11' 'libxcb' 'libxcomposite'
  'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxkbcommon-x11'
  'libxrandr' 'libxtst' 'vulkan-driver' 'vulkan-icd-loader' 'wayland' 'zlib'
)
optdepends=(
  'webkit2gtk-4.1: bot mini apps'
  'libsoup3: bot mini apps'
  'ffmpeg: editing and sending videos, video stickers'
  'pipewire: screen sharing in calls'
  'xdg-desktop-portal: screen sharing and file pickers'
)
options=('!strip' '!debug')
source_x86_64=("quill-linux-x86_64-$pkgver.tar.gz::https://github.com/shinycake/quill/releases/download/v$pkgver/quill-linux-x86_64-bundle.tar.gz")
source_aarch64=("quill-linux-aarch64-$pkgver.tar.gz::https://github.com/shinycake/quill/releases/download/v$pkgver/quill-linux-aarch64-bundle.tar.gz")
sha256sums_x86_64=('36b898109812407428c6f0d1205039cd1b3f8dd6dbb524524e0e46d53e3dcab6')
sha256sums_aarch64=('6d3087f8d49bb5aae9c978e6b1fe2777f84ff98f5910cfae896f29001bdcf52d')

package() {
  local src="$srcdir/quill-linux-$CARCH"
  install -d "$pkgdir/usr/lib/quill-telegram" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$src/." "$pkgdir/usr/lib/quill-telegram/"
  # The bundle's own installer and per-user instructions do not apply here.
  rm -f "$pkgdir/usr/lib/quill-telegram/install.sh" "$pkgdir/usr/lib/quill-telegram/README.txt"
  rm -rf "$pkgdir/usr/lib/quill-telegram/share"
  ln -s /usr/lib/quill-telegram/quill "$pkgdir/usr/bin/quill-telegram"
  install -Dm644 "$src/share/applications/org.shinycake.quill.desktop" \
    "$pkgdir/usr/share/applications/org.shinycake.quill.desktop"
  sed -i -e 's/^Exec=quill /Exec=quill-telegram /' -e 's/^Icon=quill$/Icon=quill-telegram/' \
    "$pkgdir/usr/share/applications/org.shinycake.quill.desktop"
  local icon size
  for icon in "$src"/share/icons/hicolor/*/apps/quill.png; do
    size="$(basename "$(dirname "$(dirname "$icon")")")"
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$size/apps/quill-telegram.png"
  done
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /usr/lib/quill-telegram/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s /usr/lib/quill-telegram/THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
  ln -s /usr/lib/quill-telegram/licenses "$pkgdir/usr/share/licenses/$pkgname/licenses"
}
