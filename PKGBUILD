# Maintainer: sliva0 <sliva0mk at gmail dot com>

pkgname=tgradish-bin
_pkgname=tgradish
pkgver=2.2.0
pkgrel=1
pkgdesc='Telegram stickers and emoji from videos, images or pixel art'
arch=(x86_64 aarch64)
url='https://github.com/sliva0/tgradish'
# tgradish is MIT, with libwebp (BSD-3-Clause); the GUI's fonts: Ubuntu (Ubuntu
# Font Licence 1.0), JetBrains Mono (OFL-1.1), emoji-icon-font (MIT).
license=(MIT BSD-3-Clause Ubuntu-font-1.0 OFL-1.1)
# The release build without ffmpeg, which runs the system's; the GUI dlopens
# graphics libraries and D-Bus for file dialogues at runtime. Keep in sync with
# GUI_LIBRARIES in xtask/src/package.rs, which documents where each comes from.
depends=(
  dbus
  ffmpeg
  glibc
  libgcc
  libglvnd
  libx11
  libxcb
  libxcursor
  libxi
  libxkbcommon
  libxkbcommon-x11
  libxrender
  wayland
)
optdepends=('xdg-desktop-portal: file dialogues in the GUI')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!strip !debug)
# Upstream release filenames omit the version, so include $pkgver locally to
# avoid collisions in shared download caches such as SRCDEST.
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64-system-ffmpeg.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-aarch64-system-ffmpeg.tar.gz")
sha256sums_x86_64=('2efe5f062d40dc700f1e8256f79ebd4aa40cf2e677ef64d2c111825f36e677f8')
sha256sums_aarch64=('f7310bdbf449c14be02d1984eee3c2419e6fef17ffea3ea302a710de3986c5a4')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH-system-ffmpeg"
  install -Dm755 tgradish -t "$pkgdir/usr/bin/"
  install -Dm644 man/*.1.gz -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 completions/tgradish.bash "$pkgdir/usr/share/bash-completion/completions/tgradish"
  install -Dm644 completions/_tgradish -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 completions/tgradish.fish -t "$pkgdir/usr/share/fish/vendor_completions.d/"
  install -Dm644 completions/tgradish.nu -t "$pkgdir/usr/share/nushell/vendor/autoload/"
  install -Dm644 tgradish.desktop -t "$pkgdir/usr/share/applications/"
  for icon in icons/hicolor/*/apps/tgradish.png; do
    install -Dm644 "$icon" "$pkgdir/usr/share/$icon"
  done
  install -Dm644 README.md THIRD-PARTY.txt THIRD-PARTY-CRATES.txt -t "$pkgdir/usr/share/doc/$_pkgname/"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # libwebp licence and patent grant, plus bundled GUI font licences.
  install -Dm644 licenses/* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
