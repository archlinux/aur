pkgname=x86sim
pkgver=0.24.2
pkgrel=1
pkgdesc="iPhone, iPad, Mac, Apple TV, Apple Watch and Vision Pro on your Linux PC"
arch=('x86_64')
url="https://github.com/x86sim/x86sim"
license=('GPL-3.0-or-later')
depends=(7zip bash cairo curl dbus glib2 glibc iproute2 libcap libgcc librsvg libstdc++
         libx11 libxext libxml2 libxrandr
         openssl procps-ng util-linux vulkan-icd-loader zlib)
makedepends=(bison boost clang cmake ffmpeg flex fontconfig freetype2 fuse2 giflib git git-lfs
             glib2-devel glu go libbsd libdecor libelf libglvnd libpulse libtiff libxcursor libxi
             libxkbcommon libxkbfile libxss libxtst lld llvm mesa ninja patchelf python rust
             unzip vulkan-headers wayland)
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
conflicts=(x86sim-bin x86sim-git)
# Darling reads the symbols that remain after upstream strips the binaries.
options=(!strip !debug !lto)
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('e7100304ef0c88e7643df3ad6d6600a15715a72214b4a884dca0fbdae150dd79')

prepare() {
  cd x86sim
  export GIT_CONFIG_GLOBAL="$srcdir/gitconfig"
  git config --global url.https://github.com/.insteadOf git@github.com:
  git lfs install
  git submodule update --init --depth 1 external/metal2vulkan external/idroid
  build/submodules.sh --depth 1 --jobs 8 external/dynarmic external/darling

  # Git can compress identical binary patches differently. Compare their full blob IDs.
  sed -i '/^hunks()/s@sed @sed -e "/^GIT binary patch$/,/^diff --git /{ /^diff --git /!d; }" -e @' \
    external/idroid/scripts/gpu-sources.sh
  # Arch Rust uses the stable compiler. Remove the nightly-only parallel frontend flag.
  sed -i '/export REIMS_VGPU_HEADLESS/i\    sed -i "/^rustflags = .*Zthreads/d" .cargo/config.toml &&' build/retail.sh
  # The package has no AppImage, so it does not need the AppImage runtime, which upstream builds in Docker.
  sed -i 's/ appimage_runtime}/}/' build/release/build.sh
  # Use system 7-Zip and install the AppDir before upstream packs it.
  sed -i -e '/^fetch .*github.com\/ip7z\//,/^rm -rf .*tmp-7z/d' -e '/^ln -s 7zz /d' \
    -e '/appimage-runtime-LICENSE/d' -e '/^echo "== pack"$/,$d' build/release/appimage.sh
}

build() {
  cd x86sim
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo}" X86SIM_SCRATCH="$srcdir/scratch"
  export OUT="$srcdir/out" VERSION="$pkgver-$pkgrel"
  build/release/build.sh
  build/release/appimage.sh

  cd "$OUT/AppDir"
  sed -i '/^set -e$/a unset APPIMAGE' AppRun
  cd usr/share/x86sim
  chmod -R ug-s darling
  rm payload/linux/mtlvk/target/vrooom/libvulkan.so.1
  patchelf --remove-rpath --replace-needed libreims_vgpu.so '$ORIGIN/../lib/libreims_vgpu.so' bin/gpu/bin/gpu-host
}

package() {
  cd out/AppDir
  local dest="$pkgdir/usr/lib/x86sim"
  install -Dm755 AppRun "$dest/AppRun"
  install -d "$dest/usr/share" "$pkgdir/usr/bin" "$pkgdir/usr/share/licenses"
  cp -a usr/share/x86sim "$dest/usr/share/"
  ln -s ../lib/x86sim/AppRun "$pkgdir/usr/bin/x86sim"
  ln -s ../../lib/x86sim/usr/share/x86sim/licenses "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 x86sim.desktop "$pkgdir/usr/share/applications/x86sim.desktop"
  install -Dm644 x86sim.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/x86sim.png"
}
