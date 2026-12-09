# Maintainer: QiE2035 <qie2035@qq.com>
# Co-Maintainer: executter
pkgname=filmcraft-bin
pkgver=0.21.1
pkgrel=1
pkgdesc="Video editor: edit video, color and sound — a clean-room Premiere-style editor in Rust (official binary)"
arch=('x86_64' 'aarch64')
url="https://getartcraft.com/apps/filmcraft"
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'Ubuntu-font-1.0' 'Bitstream-Vera'
         'BSD-3-Clause' 'ISC' 'MPL-2.0' 'Unicode-3.0')
depends=(
  'alsa-lib'
  'dbus'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'libva: hardware video decoding and encoding (VA-API), with a VA-API driver'
  'nvidia-utils: hardware video decoding and encoding on NVIDIA (NVDEC/NVENC)'
  'pipewire-alsa: sound output through PipeWire'
  'pulseaudio-alsa: sound output through PulseAudio'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'zenity: open and save dialogs when no portal is available'
  'xdg-utils: open links with xdg-open'
)
provides=("filmcraft=$pkgver")
conflicts=('filmcraft')
options=('!strip' '!debug')
_egui="https://raw.githubusercontent.com/storytold/egui/c4550042e06a4bb43b2c453464b21e247e295dff/crates/epaint_default_fonts/fonts"
source_x86_64=("https://github.com/storytold/filmcraft/releases/download/v$pkgver/filmcraft-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('899e882e0b09ecbb7f3903b3babc61e774fb9c517074e3f0c47afb1b91b9a172')
source_aarch64=("https://github.com/storytold/filmcraft/releases/download/v$pkgver/filmcraft-$pkgver-linux-aarch64.tar.gz")
sha256sums_aarch64=('1d4904136260dc566dc7335a7d7f2c101ba52f455aca1e43f45c2651dc296432')
# Licences of the fonts egui embeds, taken from the revision Cargo.lock pins.
source+=("egui-OFL.txt::$_egui/OFL.txt"
         "egui-UFL.txt::$_egui/UFL.txt"
         "egui-Hack.txt::$_egui/Hack-Regular.txt"
         "egui-emoji-icon-font-MIT.txt::$_egui/emoji-icon-font-mit-license.txt")
sha256sums+=('6a73f9541c2de74158c0e7cf6b0a58ef774f5a780bf191f2d7ec9cc53efe2bf2'
             '2f0015108d68627bd788d313f529c21ff4da2c2c42a5e1f3883acc83480f9002'
             '47c0cccbeec7e8614548cc485588b28149e7874188df5f41b36efebcee285c87'
             'b9d2c1d909aa149996fd4c91dcb92b2362a04431640c1d200959da94caf8cde1')

package() {
  cd "filmcraft-$pkgver-linux-$CARCH"

  install -Dm755 bin/filmcraft bin/filmcraft-cli -t "$pkgdir/usr/bin/"

  install -d "$pkgdir/usr/share"
  cp -a share/applications share/icons share/metainfo share/mime -t "$pkgdir/usr/share/"

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" \
    share/doc/filmcraft/{README.md,NOTICE,LICENSE-MIT,LICENSE-APACHE}

  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/craft-fonts/" \
    share/doc/filmcraft/OFL-*.txt

  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/egui-fonts/" \
    "$srcdir"/egui-OFL.txt "$srcdir"/egui-UFL.txt \
    "$srcdir"/egui-Hack.txt "$srcdir"/egui-emoji-icon-font-MIT.txt
}
