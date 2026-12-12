# Maintainer: johnpyp <johnpaulpenaloza@gmail.com>

pkgname=screenie-bin
_pkgname=screenie
pkgver=0.2.1
pkgrel=1
pkgdesc='Beautiful screenshots & screen recording for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/johnpyp/screenie'
license=('MIT')
depends=(
  'fontconfig' # loaded at runtime, as are libglvnd, vulkan-icd-loader, wayland
  'glib2'
  'glibc'
  'gst-libav'            # AAC audio
  'gst-plugins-bad-libs' # h264parse, NVENC
  'gst-plugins-base-libs'
  'gst-plugins-good' # MP4 muxing, PulseAudio/PipeWire capture
  'gst-plugins-ugly' # x264, when there's no hardware encoder
  'gstreamer'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libpipewire' # GNOME, KDE and portal screen casts
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'mesa'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'gst-plugin-va: hardware-encoded recordings on AMD and Intel'
  'intel-media-driver: VA-API on Intel'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('51398c0cda54b65c65c1bd27038cc1d65475e499253ce56ef2fec34dd8a1b087')
sha256sums_aarch64=('15ae010cf7085eeb48b819f6339d6d7ad300f605137600a4a18addbbd0c6c65f')

build() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-gnu"
  bin/screenie share share
  # The generated launcher and its actions must run the installed binary.
  sed -Ei 's|^Exec=.*/bin/screenie"? |Exec=/usr/bin/screenie |' share/applications/dev.johnpyp.Screenie.desktop
}

package() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 bin/screenie "$pkgdir/usr/bin/screenie"
  cp -r share "$pkgdir/usr/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
