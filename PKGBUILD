pkgname=rec
pkgver=0.2
pkgrel=1
pkgdesc='Small, shortcut driven screen recorder for X11, with zoom, drawing and instant replay'
arch=('x86_64')
url='https://github.com/saeeedhany/rec'
license=('GPL-3.0-only')
depends=('cairo' 'glib2' 'glibc' 'libcap' 'libdrm' 'libglvnd' 'libnotify' 'libpipewire' 'libpulse' 'libva'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxi' 'libxkbcommon' 'libxrandr' 'libxss' 'pango')
makedepends=('meson' 'nasm' 'python' 'vulkan-headers' 'vulkan-icd-loader')
optdepends=('dmenu: choose the app to record sound from'
            'ffmpeg: trim, make smaller copies and gifs'
            'mpv: play and trim recordings'
            'nnn: open the folder of a recording'
            'sxhkd: bind the commands to keys'
            'xclip: copy a recording to the clipboard')
conflicts=('sox')
options=('!debug' '!lto')
install=rec.install
_x264=b35605ace3ddf7c1a5d67a2eb553f034aef41d55
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://ffmpeg.org/releases/ffmpeg-9.0.tar.xz"
        "https://downloads.sourceforge.net/project/lame/lame/4.0/lame-4.0.tar.gz"
        "https://downloads.xiph.org/releases/opus/opus-1.6.1.tar.gz"
        "nv-codec-headers-13.0.19.0.tar.gz::https://github.com/FFmpeg/nv-codec-headers/archive/refs/tags/n13.0.19.0.tar.gz"
        "https://code.videolan.org/videolan/x264/-/archive/$_x264/x264-$_x264.tar.bz2")
noextract=('ffmpeg-9.0.tar.xz' 'lame-4.0.tar.gz' 'opus-1.6.1.tar.gz' 'nv-codec-headers-13.0.19.0.tar.gz' "x264-$_x264.tar.bz2")
sha256sums=('0cebd655fd60b89f3b3e02eea703224e8aecacbb9bee1e0d15f57e45f80ec692'
            '7f607a00dd0d28a729d5a4811205812eef01cf6ef6155025febb6f36a9062d52'
            '3df5124d5ad3a98312ffd7ba6a9b36230e4f8a3e66d3ce0f425e336c32d216eb'
            '6ffcb593207be92584df15b32466ed64bbec99109f007c82205f0194572411a1'
            '86d15d1a7c0ac73a0eafdfc57bebfeba7da8264595bf531cf4d8db1c22940116'
            '6eeb82934e69fd51e043bd8c5b0d152839638d1ce7aa4eea65a3fedcf83ff224')

prepare() {
  mkdir -p "$pkgname-$pkgver/recorder/subprojects/packagecache"
  cp "${noextract[@]}" "$pkgname-$pkgver/recorder/subprojects/packagecache"
}

build() {
  cd "$pkgname-$pkgver"
  unset CPPFLAGS CFLAGS LDFLAGS
  make PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  ./rec -v
}

package() {
  cd "$pkgname-$pkgver"
  unset CPPFLAGS CFLAGS LDFLAGS
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm755 build/recorder/gsr-kms-server -t "$pkgdir/usr/lib/rec"
  install -Dm644 README.md config.def.h -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 recorder/external_licenses/* -t "$pkgdir/usr/share/licenses/$pkgname"
}
