# Maintainer: sliva0 <sliva0mk at gmail dot com>

pkgname=tgradish-static-bin
_pkgname=tgradish
pkgver=2.2.0
pkgrel=1
pkgdesc='Telegram stickers and emoji from videos, images or pixel art (ffmpeg built-in)'
arch=(x86_64 aarch64)
url='https://github.com/sliva0/tgradish'
# tgradish is MIT; built-in ffmpeg is LGPL-2.1+ with libvpx (BSD-3-Clause),
# dav1d (BSD-2-Clause), and zlib (Zlib); libwebp is BSD-3-Clause; the GUI's
# fonts: Ubuntu (Ubuntu Font Licence 1.0), JetBrains Mono (OFL-1.1),
# emoji-icon-font (MIT).
license=(MIT LGPL-2.1-or-later BSD-3-Clause BSD-2-Clause Zlib Ubuntu-font-1.0 OFL-1.1)
# ffmpeg, libvpx, dav1d, and zlib are linked statically; the GUI dlopens
# graphics libraries and D-Bus for file dialogues at runtime. Keep in sync with
# GUI_LIBRARIES in xtask/src/package.rs, which documents where each comes from.
depends=(
  dbus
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
optdepends=(
  'xdg-desktop-portal: file dialogues in the GUI'
  'ffmpeg: raw ffmpeg arguments (--ffmpeg-args), which need ffmpeg as a separate program'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!strip !debug)
# Upstream release filenames omit the version, so include $pkgver locally to
# avoid collisions in shared download caches such as SRCDEST.
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-aarch64.tar.gz")
sha256sums_x86_64=('b15549227608bb34f8459e3bdf021e137511939e54311e56b39467dff9eb23e6')
sha256sums_aarch64=('be564cbc87b2ec5cd2bde29453f122664f8b28685823aa643b982e47a1aaaf8b')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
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
  # Licences for ffmpeg, its static libraries, libwebp, and bundled fonts, plus
  # the ffmpeg source notice.
  install -Dm644 licenses/* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
