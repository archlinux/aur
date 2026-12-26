pkgname=zestloops-dev
_version=0.1.1-dev.20261226.g983f783
_tag=dev-build-20261226-g983f783
pkgver=0.1.1.dev.r11.g983f783
pkgrel=1
pkgdesc="Pattern-based music production program with a mixer, instruments, effects and CLAP/VST3/VST2/LV2/LADSPA plugins (latest dev build)"
arch=('x86_64')
url="https://github.com/lemonxah/zestloops"
license=('GPL-3.0-only' 'MIT')
groups=('pro-audio')
options=('!strip' '!debug')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'jack'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'lilv'
  'serd'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'ffmpeg: export as Ogg Vorbis, Opus and MP3'
  'gtk3: windows of LV2 plugins made with GTK 3'
  'lame: export as MP3 without ffmpeg'
  'pipewire-jack: sound through PipeWire'
  'xdg-desktop-portal: file dialogs'
  'zestbay: tempo, transport and shortcuts shared with ZestBay'
  'zestkeys: instruments'
)
provides=('zestloops')
conflicts=('zestloops')
source=("$url/releases/download/$_tag/zestloops-$_version-x86_64-linux.tar.gz")
sha256sums=('714a660bad56bf856a30357d12c5f91d2c16baeacdfa3ee193efe501439f8edf')

package() {
  cd "zestloops-$_version-x86_64-linux"
  install -d "$pkgdir/usr"
  cp -r bin lib share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSE-plugin-host
}
