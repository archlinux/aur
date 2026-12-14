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
pkgver=20261214.1
pkgrel=1
_tag=a17-20261214-1
_wn_sha=29ffa3a237b0d79a751748bd9bb82c50dd577808      # waydroid-nvidia v0.2.0-rc10 release notes commit
_wn_tag=v0.2.0-rc10
_waydroid_sha=a33a5c0b31d89d6ce687381104b30aff4dd2d330
_vendor_parts=45
pkgdesc="Waydroid for Android 17 (WayDroid-ATV) with NVIDIA acceleration: NVK + ANGLE vendor image, freeform cards, host IME and clipboard"
arch=('x86_64')
url="https://github.com/cagedbird043/waydroid-a17-nvidia"
license=('GPL-3.0-or-later' 'Apache-2.0' 'MIT')
depends=(
  'nvrm-abi-data>=20261214'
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
            '93ef23cb10893ee571a9479f12bf7afef0736b50020ecb62beead179018fdeaf'
            'e7817beac7e26f7d54b2d9f49c847dab8e137c92e403825829e7abbd0b63c411'
            '124106f95e1b35c75eed8a966ab66284760fd6d02c79ad9fadd88355d4e3a2d7'
            '5fa325de02c2ef9c13f972efba98e27cdf4d2d48c0a33cf9a884ade8eaa74c50'
            '3fe5822ca2b9ed3aa6fcd9c9627679a04592837b947d7754911c3ab4c1007ec2'
            'b7bf9a8f1bef6bd9b63f769ad8f8f0686a2605cad786c35cc3c3aded799359a8'
            '5fcceeb4fc33fe0f9b9f2daaf1b36aeaf08b8caee3f043c30c83d1630040105a'
            '84fa951076d9bc6263edc3406bb172d2ac22f68064a5a7096448ecc49d5b0f54'
            'dfcb912b136111641f466b31525add59c7d216a1deca0c3db91076ae040cdae1'
            '1bfa588ec166e91ae438cb19f069deeb18900a4677613d8ffc438673db7b12e6'
            '9b713342bdd7810d617a77ffba43987f85dee8806f4daaefa0e59ead0ecf7b2a'
            '7e222ceafa1a5f3f8602d8f0a76788fc496cbe1f13bf7265bca4e41740573179'
            '127a3e0944f78c62c23bab450dba540366bfa80b2874de402f5b5b03f5940608'
            '242a8575431828572588ff11bcd102ea1a44e784d4c9ed17b4455a4463a16b8d'
            'c8b3dc0c6b99d093944c06e5f0792d9d4091d40c7f586b2e083ef3c870c85e40'
            '1d227cde497e81103e1334c2070eef363e26af7eb0d4bc53534e776f3fe44b06'
            '01ac64defdf8b40d8b068a8b576769758f3fd19a61fde29a6d7cdb85d45dc86c'
            '51151609c550dd6cd316bf0f956f18cf04e07a009e483a8f2a91035b6c2e639c'
            '768c1f23f402e615e99de6573bf4c423cb21acafcb444a52b523f45b54e716de'
            'f49c6cad9b6fa198ff2aad414adfd89ff7c37461010fc6755dea5f6d4d959801'
            '2dfb8aa0765496357b1f769fa0cebbefc7ded7abd30f37a8b96736a38ce37627'
            '7537c38493c6257364a8a6f037856af71c93fb54b9e41893a5159d7c4464b417'
            '04262f20f4f223054204135734ecd8ab165d64e783282adfe7a6db1f55a49a5c'
            '9b80218071aabe80f289712efde30c01e7c215ec8458bdc0080028989b398235'
            '2ab8b1478704b5528cd540c00b8bc752ad90d0f4b39450e75a29619e0d121d51'
            '7635789686868fd68f2c0d7b97b48f055a0f925778f70d68de33dac8d0f513b6'
            'dc2e4eaf5f1ec178f9d9b8df07284cbeb915aa992b3868ee5984816d0ded3d7b'
            '30ea5566789373521c347e185e3e5042fe2baa3ba7e88b32ae04cbf028908ca0'
            '394f868b5b2555fd78fb807b4f7d7655ddda129a63672a7dd58c6bd361af5da5'
            'b73eadd807148c3cb05df9157445650b183fe2885c7353c067f8d8fb37fcfb20'
            '637eff55f987bc7034b20920e411d590c8c6b81a71bc2af4fd6400727be005aa'
            'f640d90e14ec8fdc937dd055feddbd943e78fd998d951e217b43407ef5a9c55a'
            '3f3c7a71690e734df9e57d94612b226e16a911bba5ca126c130146b166f1e013'
            '265d8afdcf17b859270318e92782393ccc780f8d2536d5cc05e099fd6b829b90'
            '4040f8787ab94f8ee5d346c17ece03a61e82fef57d708b46414c32eed506c291'
            '362f504668a83c1d4101a05cca264899d89e1a749f4d6a29fc4b179f6c5333fe'
            '0d2ab1c080a9825463a38fb09235b645c87a1dbd8392fd2d9f5f3c437a13c80b'
            'c745fa04afb069200a83d10d42f1ad7ada95217844edc8e9f1f66779ccadaf95'
            '91a10123f93162aff21e62684bc66f342998e27e3b43cd96b224eb96cc89d52a'
            'f6a0f759878c1932683438d9a96ff836a329a98f3d64e79a01c1b797612dc463'
            'debafb7c69ae51d60c75c5a6bf4ee17728e7fe7705494711bc815afa30c35381'
            '7f1f44afbefb311a622d2527f8c13ac5de4d4dda424d7d8ddc1d5ebf2a39cb76'
            '74bf2f7a6462879c56cc8e7a056e25a5a52b3920a83b742e4563c1166fcfb8bf'
            'e77254994fc293009c39c907794def7893da760ea3b622647d814c014c36fa36'
            'ef70f06c6f33b9ac079c2fa9d6a312cd567204ef001f9220547dd9ee68250f35'
            'f8c96cd94353107f5d7fd262536fe7287877fddae4f4a7182714eae631d286c0'
            '68d9dd37d67b1fe8fa70111136fa078bfdc714c862ac854bfcf90afd4986eeaf'
            'f28ca3f8466f8ed2a6a573500b7bd97b63f8e24f382cc95dc89a7dda3f45f565'
            'bd3412d6a63d72ccfb45411a010198f1abb8e844593a5c97bac56f044beebb31'
            'a183bf34be9c4185dcf525d534d167e52d8da19a6732a1489a3b32718bdf0723'
            '8df2d798d809bbf4ab79ff7c8d2e1934049c0ce64aea03751008a53350b9a341')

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
