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
pkgver=20261130.1
pkgrel=1
_tag=a17-20261130-1
_wn_sha=29ffa3a237b0d79a751748bd9bb82c50dd577808      # waydroid-nvidia v0.2.0-rc10 release notes commit
_wn_tag=v0.2.0-rc10
_waydroid_sha=a33a5c0b31d89d6ce687381104b30aff4dd2d330
_vendor_parts=45
pkgdesc="Waydroid for Android 17 (WayDroid-ATV) with NVIDIA acceleration: NVK + ANGLE vendor image, freeform cards, host IME and clipboard"
arch=('x86_64')
url="https://github.com/cagedbird043/waydroid-a17-nvidia"
license=('GPL-3.0-or-later' 'Apache-2.0' 'MIT')
depends=(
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
            '335ec4a890fa12011322a41bbb7b07ed688c8d917d8c2db3097d0662ed0cb068'
            'e7817beac7e26f7d54b2d9f49c847dab8e137c92e403825829e7abbd0b63c411'
            '124106f95e1b35c75eed8a966ab66284760fd6d02c79ad9fadd88355d4e3a2d7'
            '5fa325de02c2ef9c13f972efba98e27cdf4d2d48c0a33cf9a884ade8eaa74c50'
            '3fe5822ca2b9ed3aa6fcd9c9627679a04592837b947d7754911c3ab4c1007ec2'
            'd348a8ba2886f35717d8560dbab942299de4b90bdf074e6d7d737afd97fe50c8'
            '900886900499b9f6f7fff4d433e59eb4f7ed967534a3ed8b47a1d4e9805867c5'
            '27d3d61839dca84751da1c7ec5fda796456b38aa160904da8361ffffaf283a89'
            '542ed7c71d2dbd9cd941b09bb30d12ff3b3ba4b22bdbc6db9223747f05d1e453'
            'f5be13e5522c651f9651507601de1fa7be088c123e463560f80e92c9dd6fb740'
            'de1cc30ba70357366e5c7ef5a2fbd223bde8cf34ef8d501823ff3f00fe5b9efa'
            '8c9d155e9ef5af462bd1a70b51d01082c8afade2b336506b5b8afc5a76a921c4'
            '4450587902ad4a323d41be8752f764a4516f2cb714cc51ee0e2e260ae74ee6b4'
            '209f7b6554cc63790abe0b4973ab702303137e292a1a0ad6ffb90f24c42486a6'
            '9620b2677892f03f1cd1e99b134a03164b0f46428d61bec2cb6dfdb44e06a592'
            'bc893d77ecad7575ad46a8ff99b91a0f75f9bc82277dd27fac2d9671cbdec53f'
            'a7008cfc27f7ada1b7029eee80a54dc53bb50111e8c4c8eb9f0a8ec27847511b'
            '8717470f76b2b47b7af9463a2700a4d97a703baf5b665db74167b8e22dbfe35f'
            '9d01908f9de121d272ae64435b1adeb420a13e4b6102f07306e268674bb8d4f9'
            '59a38c2f62e3335f97f9683e1ca44843bcdcb0569430396c45c4ac72254dbee9'
            'd179d6bb388fe0d1e1e61f38dcc35d9735dfd7e90e5bb0b0cd4da2ae41850644'
            '879c21aa69064eb8d83ab9fd3ba0bdb3468aba7af03db2c12ad2dea9be48f156'
            '9c7392b47a8b896734b8747a4a2e9e660b7bbcdfb1530ba3f90cf6e41dc9e925'
            '95f8e6e9508d3e4b8282767efc0165b242efdaaea46baa469a8cfc5bb4e594ba'
            '0470cef2b1a8521a8d8627abff8987904bc511d35192819688117f88ca03f75a'
            '4c85da2e64d5be5c45b6f815a3053919ebfba25f1a3bc89fb17082ad4af250d3'
            'a28521eae4379614d2ec166525b31f622cbb42c2d5ff8d8442bec8bb9d1fb206'
            '435de1fc7961486933d995d10d871031eefa2ea9a52dd4b9e57de58b1db01ef8'
            '9e867b238e30aadaabc090cc3d8c9c75f9910ca2947eb93fb2437e6aa3eeb235'
            'b436e33c03f9147b826e6b8d181abb86d0080de2ac7455bd3d7b925840c3fe00'
            '2f4662e1ce022401c8643bf514e07e7e58311932552587d3e19edfcda788b97c'
            '59d9483ce48b444b8bf6f999a725b6ff336d489d30b12e24b9e41f575c2dd5b0'
            'b853d8be4d9bd2b08648f86bd1319f2861efc50273993ca49e8604c3df1ddca8'
            '92ceebba0432ca8e0d599db44fe34f1ff8c0ae69a5f5718b9a803ffb491e758f'
            '2180750284ce2a3b33cb4460d2c5bf501caa8dd6b21aebd4e076f26a76f37b62'
            '0252683165febfd7919ceb282101de43c0779855148d0454cdaa5120340ae0dc'
            '30f2f7c0d839a44135aab02070b30fd5b93c1d9d035146cec7f4ffb962b9c103'
            'cdf5aea5dd0c0f123bcebd52e81770e9cc9eafa0c8aefa82900aa51e674d8b26'
            'da3d19440085fb4e5f72e1e2224c11baffe3a0b0a4de06b2bf5c30a00274c665'
            '2e0fe60433a0ecfc3e176e4d427fa79fec7104bfbf105b89cd18180ea47e1fee'
            '497dd9fafe49cb1b90ef3094cc285169a5741ad32a7df97e4b2561e98f7ebc44'
            '8efa5c245a5ed39e721a595b26af1242ff53d997334be697885b882f202676ed'
            '7a7bba08b1a5f785574880c06dfa4a64828666a62673a590385aa04d8720414f'
            '37f82dd19111668e4d4aec5b13adf163a72e028b6f82a92d9ce95956deea9e6d'
            '0a1411e36939a3da94346fbd254d184f763a83582afc421b777e52e60612dc84'
            'dc5da87916c24f8c6971e2f944cedfd3ee498bf684457ec1fc2df1d7ff5fb756'
            'cdf39c81dd29747ee89991e925dffbf1d9a96367efc6480b6e26274356fd2c0e'
            '7f799a41e711965478f504529dccfeea711f8ab741201ac7986ebc2e2216f2da'
            '88d48c54d9bc2115fa67e0fbbeffc3df709b9dd7e60abef410ba93362a4e73e6'
            '9aff1ae0e7fd7c9af32d1da4399be1f7efe418ad1fc229ec56c54b36fbb073e3'
            '590fa3f4235003b9e6437ea2ea66ec563e33977b9e27afc42b9023cbfc989cfa')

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
