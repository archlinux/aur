# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=wine-wow64-clang-v3-bin
pkgver=11.23
pkgrel=2
pkgdesc="Argonforge Clang-built Wine (64-bit) for x86-64-v3 (prebuilt)"
arch=('x86_64')
url="https://github.com/argonforge/wine-builds"
license=('LGPL-2.1-or-later')
depends=('vulkan-icd-loader' 'sdl2' 'sdl2_ttf' 'libpng' 'libjpeg-turbo' 'fontconfig' 'freetype2' 'gettext' 'libx11' 'libxcb' 'libxext' 'libxrandr' 'libxdamage' 'libxss' 'libxxf86vm' 'openal' 'alsa-lib' 'libcups' 'libgphoto2' 'libgpg-error' 'util-linux'
         'gstreamer' 'gst-plugins-base-libs' 'libpulse' 'libxkbcommon' 'ocl-icd' 'perl')
options=('!strip')
source=("wine-${pkgver}-wow64-x86-64-v3.tar.xz::https://github.com/argonforge/wine-builds/releases/download/v${pkgver}/wine-${pkgver}-wow64-x86-64-v3.tar.xz"
        "LICENSE::https://raw.githubusercontent.com/argonforge/wine-builds/master/LICENSE")
sha256sums=("a35d512f304cc6e2f7125811692b6f49eb7af37d5911adb2f5ea8a0db8fadac1"
            "01470cea2f6856abfbdc6702a6e59d390d39804457fb91ed8b8e147c0dd9b701")

package() {
  # Keep the whole Wine tree under /opt: it locates its lib/ and share/
  # directories relative to the real binary path (../lib, ../share).
  install -d "$pkgdir/opt/$pkgname"
  cp -a "wine-${pkgver}-wow64-x86-64-v3/." "$pkgdir/opt/$pkgname/"

  # Launchers in PATH (symlinks resolve to the /opt tree)
  install -d "$pkgdir/usr/bin"
  for _bin in wine wineserver wineboot winecfg wineconsole winedbg winefile winepath \
              winemine msidb msiexec notepad regedit regsvr32 widl winebuild winecpp \
              winedump winegcc wineg++ wmc wrc winemaker; do
    [ -e "$pkgdir/opt/$pkgname/bin/$_bin" ] && \
      ln -s "/opt/$pkgname/bin/$_bin" "$pkgdir/usr/bin/$_bin"
  done

  install -Dm644 "${srcdir}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
