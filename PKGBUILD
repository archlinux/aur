pkgname=x86sim-bin
pkgver=0.24.2
pkgrel=1
pkgdesc="iPhone, iPad, Mac, Apple TV, Apple Watch and Vision Pro on your Linux PC (binary release)"
arch=('x86_64')
url="https://github.com/x86sim/x86sim"
license=('GPL-3.0-or-later')
depends=(7zip bash curl dbus glibc iproute2 libcap libgcc libstdc++ libx11 libxext libxrandr
         openssl openssl-3 procps-ng util-linux vulkan-icd-loader zlib)
makedepends=(patchelf)
optdepends=('chromium: open the hub in an app window'
            'ffmpeg: record the screen and use the virtual camera'
            'libpulse: play device sound with PulseAudio'
            'pipewire-audio: play device sound with PipeWire'
            'tesseract-data-eng: answer permission prompts with x86sim dismiss'
            'unzip: install IPA files'
            'wl-clipboard: share the Wayland clipboard'
            'xclip: share the X11 clipboard'
            'xsel: share the X11 clipboard'
            'xdg-utils: open the hub in a browser'
            'librsvg: build asset catalogs with SVG images'
            'poppler: build asset catalogs with PDF images'
            'libheif: build asset catalogs with HEIC images'
            'base-devel: build xtool'
            'git: build xtool'
            'python: build xtool'
            'libimobiledevice: build xtool'
            'libedit: build xtool'
            'ninja: build the app toolchain'
            'rsync: copy app build products'
            'usbmuxd: connect physical devices'
            'xz: build xtool'
            'zip: build xtool and app archives')
provides=("x86sim=${pkgver}")
conflicts=(x86sim x86sim-git)
options=(!strip !debug)
source=("${url}/releases/download/v${pkgver}/x86sim-${pkgver}-x86_64.AppImage")
sha256sums=('61708206addceaf5a007de1eb27ca502e73093a80e0609c5761c31068d283e39')

prepare() {
  chmod +x "x86sim-${pkgver}-x86_64.AppImage"
  "./x86sim-${pkgver}-x86_64.AppImage" --appimage-extract >/dev/null
  cd squashfs-root
  # The AppImage runtime extracts directories with mode 0700.
  chmod -R a+rX,ug-s usr
  # The launcher enables self-updates only when APPIMAGE points to a file.
  sed -i '/^set -e$/a unset APPIMAGE' AppRun
  cd usr/share/x86sim
  # The Darling fork and Vrooom driver implement x86Sim-specific guest interfaces.
  rm bin/{7z,7zz,LICENSE.7zip} payload/linux/mtlvk/target/vrooom/libvulkan.so.1
  patchelf --remove-rpath --replace-needed libreims_vgpu.so '$ORIGIN/../lib/libreims_vgpu.so' bin/gpu/bin/gpu-host
}

check() {
  cd squashfs-root/usr/share/x86sim
  local file libs dynamic
  while IFS= read -r -d '' file; do
    dynamic=$(readelf -d "$file" 2>/dev/null) || continue
    if [[ $dynamic == *'(RPATH)'* || $dynamic == *'(RUNPATH)'* ]]; then
      echo "Unexpected library search path in $file" >&2
      return 1
    fi
    [[ $dynamic == *'(NEEDED)'* ]] || continue
    libs=$(ldd "$file")
    if [[ $libs == *'not found'* ]]; then
      printf '%s\n%s\n' "$file" "$libs" >&2
      return 1
    fi
  done < <(find . -type f \( -perm /111 -o -name '*.so*' \) -print0)
}

package() {
  cd squashfs-root
  local dest="$pkgdir/usr/lib/x86sim"
  install -Dm755 AppRun "$dest/AppRun"
  install -d "$dest/usr/share" "$pkgdir/usr/bin" "$pkgdir/usr/share/licenses"
  cp -a usr/share/x86sim "$dest/usr/share/"
  ln -s ../lib/x86sim/AppRun "$pkgdir/usr/bin/x86sim"
  ln -s ../../lib/x86sim/usr/share/x86sim/licenses "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 x86sim.desktop "$pkgdir/usr/share/applications/x86sim.desktop"
  install -Dm644 x86sim.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/x86sim.png"
}
