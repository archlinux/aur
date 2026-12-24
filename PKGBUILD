# Maintainer: cagedbird043 <cagedbird043@gmail.com>
# waydroid-a17-nvidia-bin — Waydroid for Android 17 (WayDroid-ATV LineageOS 24.0) on NVIDIA GPUs.
#
# Ships the host side of waydroid-nvidia (Shiro836/waydroid-nvidia v0.2.0-rc10) with the patches of
# https://github.com/cagedbird043/waydroid-a17-nvidia (A17 vendor support, KernelSU seccomp, hwcomposer
# clipboard, host folder sharing, the rc11 video and NVK fixes, NVENC encoders), the nvidia-prolapse vendor image
# built from that repository (NVK + ANGLE, NVDEC, NVENC, freeform cards, host IME), the native bundle it was built
# against (dual-queue NVK, Rust RM with the rc11 video decoder and the NVENC encoder, Codec2 service built against
# Android 17) and a KWin script that reopens cards where they were closed.
# The Android system image is not included: waydroid-nvidia-setup downloads it (see post_install).

pkgname=waydroid-a17-nvidia-bin
pkgver=20261224.1
pkgrel=1
_tag=a17-20261224-1
_wn_sha=29ffa3a237b0d79a751748bd9bb82c50dd577808      # waydroid-nvidia v0.2.0-rc10 release notes commit
_wn_tag=v0.2.0-rc10
_waydroid_sha=a33a5c0b31d89d6ce687381104b30aff4dd2d330
_vendor_parts=45
pkgdesc="Waydroid for Android 17 (WayDroid-ATV) with NVIDIA acceleration: NVK + ANGLE vendor image, freeform cards, host IME and clipboard"
arch=('x86_64')
url="https://github.com/cagedbird043/waydroid-a17-nvidia"
license=('GPL-3.0-or-later' 'Apache-2.0' 'MIT')
depends=(
  'nvrm-abi-data>=20261224'
  # waydroid runtime (matches extra/waydroid)
  'lxc' 'python' 'python-gbinder>=1.3.0' 'python-gobject' 'nftables' 'dnsmasq'
  'gtk3' 'python-dbus' 'pulse-native-provider'
  'binutils'   # readelf: the setup checks guest ABI and SONAMEs
  'e2fsprogs'  # debugfs: the release gate reads the bionic runtime from system.img
  'erofs-utils'  # dump.erofs: the release gate reads vendor.img
  'util-linux' # unshare (gate), mount idmap (shared folders)
  # host Venus renderer (venus driver mode)
  'libepoxy' 'libdrm' 'mesa' 'libx11' 'expat' 'vulkan-icd-loader'
)
makedepends=('zstd' 'git')   # git apply: the waydroid-nvidia patches carry binary test streams
optdepends=(
  'nvidia-open: the NVIDIA open kernel module the vendor image runs on'
  'kernelsu-dkms: root in the container (see the repository kernelsu/README.md)'
)
provides=('waydroid')
conflicts=('waydroid' 'waydroid-nvidia-bin')
options=('!strip' '!debug')
install=waydroid-a17-nvidia.install
_wn_rel=https://github.com/Shiro836/waydroid-nvidia/releases/download/$_wn_tag
_rel=$url/releases/download/$_tag
source=(
  "waydroid-nvidia-$_wn_sha.tar.gz::https://github.com/Shiro836/waydroid-nvidia/archive/$_wn_sha.tar.gz"
  "waydroid-a17-nvidia-$_tag.tar.gz::$url/archive/refs/tags/$_tag.tar.gz"
  "waydroid-$_waydroid_sha.tar.gz::https://github.com/waydroid/waydroid/archive/$_waydroid_sha.tar.gz"
  "$_wn_rel/waydroid-nvidia-host-x86_64-$_wn_tag.tar.zst"
  "$_wn_rel/waydroid-nvidia-guest-android-x86_64-$_wn_tag.tar.zst"
  "$_wn_rel/waydroid-nvidia-guest-prebuilts-$_wn_tag.tar.zst"
  "waydroid-a17-nvidia-native-x86_64-$_tag.tar.zst::$_rel/waydroid-a17-nvidia-native-x86_64.tar.zst"
)
for (( _part=0; _part<_vendor_parts; _part++ )); do
  printf -v _suffix '%02d' "$_part"
  source+=("vendor-$_tag.img.zst.part$_suffix::$_rel/vendor.img.zst.part$_suffix")
done
unset _part _suffix
noextract=(
  "waydroid-nvidia-host-x86_64-$_wn_tag.tar.zst"
  "waydroid-nvidia-guest-android-x86_64-$_wn_tag.tar.zst"
  "waydroid-nvidia-guest-prebuilts-$_wn_tag.tar.zst"
  "waydroid-a17-nvidia-native-x86_64-$_tag.tar.zst"
)
sha256sums=('4dc67241bf35189d4490306611f7f52e49117d04511a60999e96328f010dd84f'
            '04ebeb086feb7d22d3f505910943fbafb6e5398fa7841b8dcec62a18ebf8ad9f'
            'e7817beac7e26f7d54b2d9f49c847dab8e137c92e403825829e7abbd0b63c411'
            '124106f95e1b35c75eed8a966ab66284760fd6d02c79ad9fadd88355d4e3a2d7'
            '5fa325de02c2ef9c13f972efba98e27cdf4d2d48c0a33cf9a884ade8eaa74c50'
            '3fe5822ca2b9ed3aa6fcd9c9627679a04592837b947d7754911c3ab4c1007ec2'
            '6f4382b7c4ba7e755d06b8befbe2ee86063c06c58a8e10a4dab3420289f1f479'
            '3292559136a7adc3e19e946c43e7f50adf1b035ad242a73bbf815621a0c02ae2'
            'd017752bf252090f21e9c261929b84fa4a201da17b3ac5541ccc8c929e67694f'
            '5f286153e27a3c913d5b6b789f5d43976f2adce970b078b3f72b67ff87bfdd2b'
            '4764ce0579221c61f89106ae0c8af2a5f2496e632cd40680f102797b9ae06b2c'
            '66e131f6417420146ce9dc2d2096efc7d07be90973147752d068e077152e8f14'
            'b971b7c6a44aedec2f937061e72a9f9411278d616ffcc59c94f8d5c48e6b6d11'
            'ae1706bf4545e448b4dab9ae04af363fb1fcd950b7feda2a69683eda317fe5d5'
            'ac398c669d85db25004e311bb4a49f4fa259468ce2d9cefedb39d69905a6b02e'
            '7681c29040793d9742bd3151bd605b230fb1afcbe87ab3bf6a05e5eaf9b08d85'
            '1de97e801adb9c8c2e0e5cdeb6eaca10e520a2e529804aaee204d190556a2892'
            '91018fd85b6bf4772b70240c927f582f3c995d702e9390069a808062cce568eb'
            '9472bb8d5c85c2f8df76f33d2bbe38ed7b8c9b20b987f4864cad057bac01d418'
            '367fff2f01bcb934045a0a5958a203c437ca12b1df469eef51d80d695e60fed3'
            '249d97fa146f6cd442a0b11f78d0fb3c807324410ec9c4eb1310b93810baf2a3'
            'a540733dd51adffd371dd5496338aa09f75a93c656ca9678bd38eb38d223d0a6'
            'deed301417156cafd9c118cad9324e207d06d07bb779629c25907374aa86d389'
            '2d41abface3f99553cd7e482e8403a75304b92ee891a43b334473a9ec3c2c917'
            'cb20d5b672fd73eac54b2c66061d16342c42f88e6c697463b36a88328e83f817'
            '82f97c1cf4680d1e0a5f12a3df778a531ab5978ab011384ef1de6cda41c5b333'
            '8d81c2f16fd2aed83597f921b015761f2022275e6a8e05b9ef54c654f55347bd'
            'f9f6dd8865be47d88870e637127cd1d888479e712818c234c44000c323aeed1e'
            'f924b8800e47a727d3081706a74cdb98767be231b198c4bf1c572f9f2a811ae2'
            '6b7d8b611534aa1c20b6bcd41bd60eac737dd45c8d8ea54aeccde1fea8c3ba4f'
            '4a508724431ef818067dda5e312b3548f475c4fcf77a3daeed5557dad4f8486a'
            '1819ad7c21219fc1ba786c442b195d0c8169c28d6e4695a4b3e5321b9b15276e'
            'e94c87d403702673ed15ff6726efbb448ca0d11e6b42f9a7678d0173287307cc'
            '9dfc002607493c8f514f7ae6811f73fe0606b9bc47da830bb04d4a18d31ee278'
            'c6395688a53a41673f2ccbffb8968c0f541f329d0d58c27f9f20609b932f8abf'
            '27ed0142a6f31520fb0167cf44a88df746ad19eac9d78635a1491123e95d3bc2'
            'b8f17bdbd9c20ef1d1769dcd06ee36705a9a563efe32757e5147a30918fb73ac'
            'e76f91aec5ec7a3d1c37dc21024a8d0735c3fe40af8d92ce2b5ded9f530d5333'
            '1d71b88398f044e990edb639606d22b47fd355c6b9423032ef30366133599e95'
            'ba98203fe5b40e73cd7d5e6653194e8443fef5cd351841e6e713bb2bb0f822bd'
            'd1f53217a61dc5c0b8ece1df744f420834d1d12e8cb5dfc98b47f2bb346dc245'
            '41d8619ac267373d2e71c8c5056be1369cbb4bef81293013621ea5c1f7eb3457'
            '296b2e7101827a63371386f064512affae09ecd302d60459b4e628b047dfc6de'
            '7967f7c805c34688007ffe0952a97eedd8034ce21b8081335e71c6618a69489a'
            '89c0802770f43b25eff8b0f696c80a8d8c89c3feb13e9e62bf23286ee48c83df'
            'e05d39b5240c5252706776e1399086e0a74ac34a8d809e2fb5f5d51166870000'
            '2da79756d9248cd17c913742acc866eabe45e61914308aba6d140ad9310a2100'
            'c99ced0b8ee51da622f571f1ac6f381275a87e1c0e7680e4794c700e94813417'
            '320712cabc5b25ebf741a6eb9e2c185d2c51110132b57030b69b41e748777f34'
            '150fba3fda57217decdf91af1a68a363305ba845e33f96028d279fe1fdf310b8'
            '29424a2f20b5969dd79870650fbf008c2890d354f6fc426640c07e63ab4c89a0'
            'a6a702971cb2338d302ce24654a1eaf788d6230d328f72f2b47987c05f35bcc5')

prepare() {
  local wn="$srcdir/waydroid-nvidia-$_wn_sha" a17="$srcdir/waydroid-a17-nvidia-$_tag" p
  # outside any repository: inside one (makepkg run from a git checkout) git apply would silently skip every path
  for p in "$a17"/patches/waydroid-nvidia/*.patch; do
    GIT_CEILING_DIRECTORIES="$srcdir" git -C "$wn" apply --whitespace=nowarn "$p"
  done
  grep -q 'rustc-cdylib-link-arg=-Wl,-soname' "$wn/nvidia-prolapse/driver-source/native/build.rs"

  cd "$srcdir/waydroid-$_waydroid_sha"
  patch -s -p1 < "$wn/patches/waydroid/0001-nvidia-integration.patch"
  for p in "$wn"/waydroid/000[1-9]-*.patch; do
    patch -s -p1 < "$p"
  done
  cmp "$wn/waydroid/nvidia_native.py" tools/helpers/nvidia_native.py

  cd "$srcdir"
  mkdir -p host guest
  bsdtar -C host  -xf "waydroid-nvidia-host-x86_64-$_wn_tag.tar.zst"
  bsdtar -C guest -xf "waydroid-nvidia-guest-android-x86_64-$_wn_tag.tar.zst"
  bsdtar -C guest -xf "waydroid-nvidia-guest-prebuilts-$_wn_tag.tar.zst"
}

build() {
  cd "$srcdir"
  # the native bundle the vendor image names in ro.vendor.nvidia_prolapse.build_record
  rm -rf native && mkdir native
  bsdtar -C native -xf "waydroid-a17-nvidia-native-x86_64-$_tag.tar.zst"
  cat vendor-$_tag.img.zst.part[0-9][0-9] | zstd -dq -o vendor.img -f
  rm -rf vendor-ota && mkdir vendor-ota
  python "waydroid-nvidia-$_wn_sha/packaging/vendor-ota.py" vendor.img native/BUILD-RECORD.json vendor-ota \
    --tag "$_wn_tag-a17" --repo cagedbird043/waydroid-a17-nvidia
  rm -f vendor.img
}

package() {
  local wn="$srcdir/waydroid-nvidia-$_wn_sha" aur="$srcdir/waydroid-nvidia-$_wn_sha/packaging/aur/waydroid-nvidia-bin"

  # 1. patched waydroid (same layout as extra/waydroid)
  make -C "waydroid-$_waydroid_sha" install DESTDIR="$pkgdir" USE_NFTABLES=1
  # the system interpreter, which has the dbus/gobject/gbinder bindings: `env python3` follows the
  # caller's PATH (pyenv, conda, linuxbrew) and waydroid then fails on `import dbus`
  sed -i '1s|^#!.*python3.*$|#!/usr/bin/python3|' "$pkgdir/usr/lib/waydroid/waydroid.py"

  # 2. host Venus renderer (private libdir; unit sets LD_LIBRARY_PATH)
  install -Dm755 host/virgl_test_server host/virgl_render_server host/libvirglrenderer.so.1 \
    -t "$pkgdir/usr/lib/waydroid-nvidia"

  # 3. guest stack of the venus mode, Android-relative paths kept
  local rel
  for rel in vendor/lib/hw/vulkan.virtio.so vendor/lib/egl/libEGL_angle.so vendor/lib/egl/libGLESv1_CM_angle.so \
             vendor/lib/egl/libGLESv2_angle.so vendor/lib64/hw/vulkan.virtio.so vendor/lib64/egl/libEGL_angle.so \
             vendor/lib64/egl/libGLESv1_CM_angle.so vendor/lib64/egl/libGLESv2_angle.so \
             vendor/lib64/libgbm_mesa_wrapper.so vendor/lib64/hw/hwcomposer.waydroid.so; do
    install -Dm644 "guest/$rel" "$pkgdir/usr/lib/waydroid-nvidia/guest/$rel"
  done
  install -Dm755 guest/system/bin/surfaceflinger "$pkgdir/usr/lib/waydroid-nvidia/guest/system/bin/surfaceflinger"

  # 4. nvidia-prolapse: vendor image, the native bundle it was built against, gate/install tools
  bash "$wn/packaging/native/install-native.sh" "$wn" "$srcdir/waydroid-a17-nvidia-native-x86_64-$_tag.tar.zst" \
    vendor-ota/waydroid-nvidia-vendor-x86_64-$_wn_tag-a17.zip vendor-ota/waydroid-nvidia-vendor-ota-$_wn_tag-a17.json \
    "$pkgdir" "$_wn_tag"
  install -Dm644 "$aur/waydroid-nvidia-driver.hook" "$pkgdir/usr/share/libalpm/hooks/90-waydroid-nvidia-driver.hook"
  install -Dm755 "$aur/driver-update-note" "$pkgdir/usr/lib/waydroid-nvidia/driver-update-note"

  # 5. host integration
  install -Dm644 "$aur/wd-venus.service" "$pkgdir/usr/lib/systemd/user/wd-venus.service"
  install -Dm644 "$aur/waydroid-venus.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/waydroid-venus.conf"
  install -Dm755 "$aur/waydroid-nvidia-setup" "$pkgdir/usr/bin/waydroid-nvidia-setup"
  install -Dm644 "$aur/waydroid-nvidia.rules" "$pkgdir/usr/lib/udev/rules.d/70-waydroid-nvidia.rules"
  install -Dm644 "$aur/waydroid-nvidia-gpu.rules" "$pkgdir/usr/lib/udev/rules.d/70-waydroid-nvidia-gpu.rules"

  # 6. KWin script: cards reopen where they were closed (enable in System Settings > Window Management > KWin Scripts)
  install -d "$pkgdir/usr/share/kwin/scripts"
  cp -r --no-preserve=ownership,mode "waydroid-a17-nvidia-$_tag/host/kwin-waydroid-placement" \
    "$pkgdir/usr/share/kwin/scripts/waydroid-placement"
}
