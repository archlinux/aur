# Maintainer: Youknow-sys <samani0019 at gmail dot com>

pkgname=courage-reborn-bin
pkgver=1.0.0
pkgrel=2
pkgdesc='Native PC port of The Legend of Zelda: Twilight Princess (bring your own game dump)'
arch=('x86_64')
url='https://github.com/Linifadomra/Courage-Reborn'
license=('CC0-1.0' 'MIT' '0BSD' 'PolyForm-Noncommercial-1.0.0')
depends=(
  'glibc' 'hicolor-icon-theme' 'libffi' 'libgcc' 'libglvnd' 'libstdc++' 'openssl-3' 'zlib'
  'libx11' 'libxcursor' 'libxext' 'libxi' 'libxkbcommon' 'libxrandr'
  'vulkan-driver' 'vulkan-icd-loader' 'wayland'
)
makedepends=('patchelf')
optdepends=(
  'pipewire: PipeWire audio'
  'libpulse: PulseAudio audio'
  'alsa-lib: ALSA audio'
  'gtk3: native file dialogs'
)
provides=('courage-reborn')
conflicts=('courage-reborn')
options=('!strip' '!debug')
_appimage="CR-$pkgver.AppImage"
source=("$_appimage::$url/releases/download/$pkgver/CR.Linux.$pkgver.AppImage")
sha256sums=('bd2a44b05bfe290bbc435f9d82e288432c8de92d184ecd68d6fdb0be8aed9807')

prepare() {
  chmod +x "$_appimage"
  ./"$_appimage" --appimage-extract >/dev/null
  sed -i 's/^Exec=CourageReborn/Exec=courage-reborn/' squashfs-root/*.desktop
}

package() {
  local appdir="$pkgdir/usr/lib/courage-reborn"

  install -d "$appdir" "$pkgdir/usr/bin" "$pkgdir/usr/share"
  cp -a squashfs-root/usr/bin/{CourageReborn,augment.bin,ui} "$appdir/"
  cp -a squashfs-root/usr/lib/{libdxcompiler.so,libc++.so.1,libc++abi.so.1,libunwind.so.1} "$appdir/"
  patchelf --set-rpath '$ORIGIN' "$appdir"/{CourageReborn,libc++.so.1,libc++abi.so.1}
  ln -s /usr/lib/courage-reborn/CourageReborn "$pkgdir/usr/bin/courage-reborn"

  cp -a squashfs-root/usr/share/icons "$pkgdir/usr/share/"
  install -Dm644 squashfs-root/*.desktop -t "$pkgdir/usr/share/applications/"
  chmod -R u=rwX,go=rX "$pkgdir"
}
