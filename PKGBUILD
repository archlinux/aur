# Maintainer: federico.cerruti

# Named glider-tg because "glider" is an unrelated proxy tool in [extra]
pkgname=glider-tg-bin
_name=glider
pkgver=0.3.0
pkgrel=1
_tdcommit=6d509061574d684117f74133056aa43df89022fc
_rlottiecommit=1dd47cec7eb8e1f657f02dce9c497ae60f7cf8c5
pkgdesc='Telegram client for the GNOME desktop, fork of Paper Plane (prebuilt)'
arch=('x86_64')
url='https://github.com/taiwbi/glider'
license=('GPL-3.0-or-later AND LGPL-2.1-or-later AND BSL-1.0 AND FTL AND MIT AND OFL-1.1')
depends=(
  'cairo'
  'fontconfig'
  'fribidi'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gst-libav'
  'gst-plugins-bad-libs'
  'gst-plugins-base-libs'
  'gst-plugins-good'
  'gstreamer'
  'gtk4'
  'harfbuzz'
  'hicolor-icon-theme'
  'libadwaita'
  'libepoxy'
  'libgcc'
  'libjpeg-turbo'
  'libpng'
  'libshumate'
  'libstdc++'
  'libtiff'
  'libx11'
  'libxcursor'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxinerama'
  'libxkbcommon'
  'libxrandr'
  'openssl-3' # the bundled TDLib links to libssl.so.3
  'pango'
  'wayland'
  'zlib'
)
provides=("glider-tg=$pkgver")
# glider=$pkgver is upstream's own package, not the proxy tool
conflicts=('glider-tg' 'glider-telegram-bin' "glider=$pkgver")
replaces=('glider-telegram-bin') # former name of this package
options=('!strip' '!debug')
_rlottie="https://raw.githubusercontent.com/taiwbi/rlottie/$_rlottiecommit/licenses"
source=(
  "$url/releases/download/v$pkgver/$_name-$pkgver-1-x86_64.pkg.tar.zst"
  "LICENSE.tdlib-$_tdcommit::https://raw.githubusercontent.com/tdlib/td/$_tdcommit/LICENSE_1_0.txt"
  "$_rlottie/COPYING.FTL"
  "$_rlottie/COPYING.PIX"
  "$_rlottie/COPYING.RPD"
  "$_rlottie/COPYING.STB"
)
sha256sums=('6daaaf231137c62617090b00c984d95e29bd4fbeaa1ef783149481aafaa70d17'
            'c9bff75738922193e67fa726fa225535870d2aa1059f91452c411736284ad566'
            'e60d07dfb2c5264f9f405fa52bf0d4f85429dd9ae1bc2ffcff8af1924ef720d1'
            'c18a4f313d1642d1d58a5684c0a9eb043029b5a72187cefd058b13068467496b'
            'a140e5d46fe734a1c78f1a3c3ef207871dd75648be71fdda8e309b23ab8b1f32'
            'f4af1b4500330b85966a7919d3fcc10289fb8b4f49de65c59c40f3d832eaabaf')

prepare() {
  # Do not clash with /usr/bin/glider from the proxy tool
  sed -i "s/^Exec=$_name\b/Exec=glider-tg/" usr/share/applications/ir.taiwbi.Glider.desktop
}

package() {
  cp -a usr "$pkgdir/"

  # The binary has a runpath to its private libraries, so upstream's wrapper is not needed
  rm "$pkgdir/usr/bin/$_name"
  ln -s "/usr/lib/$_name/$_name" "$pkgdir/usr/bin/glider-tg"

  # Leftovers: an empty build directory, a duplicate library and a development symlink
  rmdir "$pkgdir/usr/lib/$_name/"libgtk-4.so.*.p
  rm "$pkgdir/usr/lib/$_name/"{libtdjson,librlottie}.so

  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "LICENSE.tdlib-$_tdcommit" "$licenses/LICENSE.tdlib"
  install -Dm644 COPYING.{FTL,PIX,RPD,STB} -t "$licenses/rlottie/"
  install -Dm644 "usr/share/$_name/fonts/OFL.txt" "$licenses/LICENSE.vazirmatn"
}
