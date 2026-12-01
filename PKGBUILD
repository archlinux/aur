# Maintainer: GearHead87 <57955583+GearHead87@users.noreply.github.com>
#
# Kept in https://github.com/GearHead87/Nitid (packaging/arch/aur/nitid); the release workflow fills in the version
# and checksums (packaging/arch/aur/update.sh) and publishes it to the AUR. Prebuilt instead (no CUDA needed to
# build): nitid-bin.
#
# One build, four packages: libnitid (the engine, its DLSS module and the setup scripts), nitid (the player),
# nitid-qt (the player with a Qt Quick interface), nitid-cli (export, virtual camera, benchmarks).

pkgbase=nitid
pkgname=(libnitid nitid nitid-qt nitid-cli)
pkgver=0.12.1
pkgrel=1
pkgdesc='Video player that sharpens and smooths video on NVIDIA RTX: AI upscaling, frame generation, DLSS'
arch=(x86_64)
url='https://github.com/GearHead87/Nitid'
license=(MIT)
makedepends=(
  cmake ninja cuda vulkan-headers cli11
  mingw-w64-gcc           # the DLSS 5 helper is a small Windows program (it runs under Steam's Proton)
  # everything the packages depend on
  nvidia-utils vulkan-icd-loader ffmpeg libass soundtouch fontconfig libpipewire dbus
  sdl3 qt6-base qt6-declarative qt6-wayland
  nitid-vfx-runtime       # libnitid needs it at run time (pacman checks a split package's dependencies here)
)

# NVIDIA's SDK files the build needs (pinned like packaging/linux/versions.env), fetched from NVIDIA's GitHub one by
# one (the DLSS repository is 900 MB); the names carry the commit, so a cached copy is never the wrong one. The DLSS headers and static loader end up in libnitid-dlss.so only.
_vfx_commit=f12bd18929e9065cff4f24cb93ac5f4202dc1c4a
_vfx_files=(nvvfx/include/nvCVImage.h nvvfx/include/nvCVStatus.h nvvfx/include/nvTransferD3D.h
            nvvfx/include/nvTransferD3D11.h nvvfx/include/nvVideoEffects.h LICENSE)
_dlss_version=310.9.16
_dlss_commit=9981c6350dc58c0ce21f024fd65e31e851c31689
_dlss_files=(LICENSE.txt lib/Linux_x86_64/libnvsdk_ngx.a
             include/nvsdk_ngx.h include/nvsdk_ngx_defs.h include/nvsdk_ngx_defs_dlssd.h include/nvsdk_ngx_defs_dlssg.h
             include/nvsdk_ngx_defs_vk.h include/nvsdk_ngx_helpers.h include/nvsdk_ngx_helpers_cuda.h
             include/nvsdk_ngx_helpers_d3d.h include/nvsdk_ngx_helpers_dlssd.h include/nvsdk_ngx_helpers_dlssd_cuda.h
             include/nvsdk_ngx_helpers_dlssd_d3d.h include/nvsdk_ngx_helpers_dlssd_vk.h include/nvsdk_ngx_helpers_dlssg.h
             include/nvsdk_ngx_helpers_dlssg_d3d.h include/nvsdk_ngx_helpers_dlssg_vk.h include/nvsdk_ngx_helpers_vk.h
             include/nvsdk_ngx_loader.h include/nvsdk_ngx_params.h include/nvsdk_ngx_params_dlssd.h
             include/nvsdk_ngx_params_dlssg.h include/nvsdk_ngx_standalone_common.h include/nvsdk_ngx_standalone_cuda.h
             include/nvsdk_ngx_vk.h)
_imgui_version=1.93.0  # apps/nitid/CMakeLists.txt (NITID_IMGUI_VERSION)

source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "imgui-$_imgui_version.tar.gz::https://github.com/ocornut/imgui/archive/refs/tags/v$_imgui_version.tar.gz")
for _f in "${_vfx_files[@]}"; do
  source+=("vfx-${_vfx_commit::12}-${_f//\//_}::https://raw.githubusercontent.com/NVIDIA-Maxine/Maxine-VFX-SDK/$_vfx_commit/$_f")
done
for _f in "${_dlss_files[@]}"; do
  source+=("dlss-${_dlss_commit::12}-${_f//\//_}::https://raw.githubusercontent.com/NVIDIA/DLSS/$_dlss_commit/$_f")
done
noextract=("dlss-${_dlss_commit::12}-lib_Linux_x86_64_libnvsdk_ngx.a")
sha256sums=('14ce430d2f10c0bb2f05d895007dbf4b616272579c8955528e01967eb48468cf'
            'f7bf6bc76e5d79d40d751096663e6c5d18daf08129dd52e7f7b09e4251c8eeee'
            'ee3049816378ca612ad1b26044b7eaa202340d8c881c9ed5dde46050229650de'
            '3ca630f750f87aac6775abceeb1e9854d20341f7d03cf866f9e932af14d91197'
            '9ebc84e07fa1465bbc1190c39fa70b01f04030533435ca5ef110c8465238081d'
            '117ac2f832be4329728e55d910edb94e5941c90d36716b5f4137ca6014643e3c'
            'efe1626654d5437ac549f95599fb8c34fcc026444871647d7945520cf3239aca'
            '7ecb1c29ee6e1ce821ec74c540f8eeda62040a8f8a8cc109c08db4ff9ae55e56'
            'd4216e39ebef5f9b50a6712ebb37beeb5379862a67733a9999c651f21592aaf0'
            'd3c50bb0d9624fc35e502a8e929b8fc1e2b505017ebdb84c0d5b627e11a235df'
            'dc38e7467cf415379c9d12ae1b6e4a494c453ed92720fb53e92aecb523e7b848'
            'ea23f33497cd274860d1c25a97644fce807dcb0037c594547203343103fad03e'
            '2e97fe1595b1334f71b51724f2cb67496e8c296a7a2eec5606da53055882e716'
            'c29765ab9e0125f9d724ae9811cc2abe03738d17486ec8eee80d78a1504549e1'
            '0a24d0861ace7d6b9362a67b7f08bea1b33ea123c5ce730b19133de8a891d031'
            '5bcbadfe7478b802cf6d3aca4dc5ddd7d0889b99726e69c63f9e9bd555f44471'
            'f2851a76107bdf4fbcb7b261f3c35573c312d8ecb4bc18fb02d9e2cec7705042'
            'ec75224f36ed6580baaf250fa83620405ad81a1d98c2c436654a0c9cf6a6b8ba'
            'a25fdda925b479dfe869593aeba311ef08793da54e0391f2fe2fe756cbef5532'
            '7e35cde214d905346a487b9a28c05d35e1c55b480e237fe3de69580a7e332730'
            '6df9d02c6f47feee3afc8d12340a9f554a7ddce4ddacb1b6a13a42b26c2c6293'
            '11df8fbda532a97fe867c8ef2b40058b49b7898183710f3468e55b1eedb8f40b'
            '6881d21419c40c78ec948b326902ece09fc112b0223144d51c4905f3fced7a1f'
            '6335ebcb95de39a361e87fe0257d6ce0723e5d8deaa15db3b35afacf2b3f4220'
            'b371d90b9f4372b9a415e68a0afbdc2f31b7b552e219a9637d848749bc965316'
            'c192bff72138f12f770db48e12c1d8f712dfc81ea0e8e055ebb27d8dd1b31623'
            'abdf5f66a692620538357d29fdf78e3e2a677ee8140b7a638962ecb766585e75'
            '943bc8cc5cdae03b6303016fbad3183636f2335ae27a2d18776798c3b4efabbc'
            'd41e3ba8f1d72583b55273092c99bf426dc4a0d46de827229e25d5b1325a370e'
            'c24fa5aa68ffa2808c828b75cfa32843f1606f80a145f84055ac450d7e6c74ad'
            '38413c3338b0aea0202c07da95d426bfee7080a42913823fa2d9dd585b087b53'
            'b23436ed5040051ac8e81554c9af080f2463c941435bbc3b82222e5431a09499'
            '2d364ce7132881eb669e9498fd570d74cba563b1fbebc82c235f8e1ad2dd8b6d')

prepare() {
  # The SDK folders the build expects
  mkdir -p vfx-sdk/nvvfx/include dlss-sdk/include dlss-sdk/lib/Linux_x86_64
  for f in "${_vfx_files[@]}"; do cp -L "vfx-${_vfx_commit::12}-${f//\//_}" "vfx-sdk/$f"; done
  for f in "${_dlss_files[@]}"; do cp -L "dlss-${_dlss_commit::12}-${f//\//_}" "dlss-sdk/$f"; done
}

build() {
  # nvcc, and the host compiler Arch's cuda package sets for it (/etc/profile.d/cuda.sh)
  export CUDA_PATH=/opt/cuda PATH="/opt/cuda/bin:$PATH"
  export NVCC_CCBIN=$(sed -nE "s/^export NVCC_CCBIN='?([^']*)'?$/\1/p" /etc/profile.d/cuda.sh)
  cmake -S "Nitid-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DNITID_VFX_INCLUDE_DIR="$srcdir/vfx-sdk/nvvfx/include" -DNITID_VFX_RUNTIME_DIR= \
    -DNITID_DLSS_SDK_DIR="$srcdir/dlss-sdk" -DNITID_DLSS_SDK_VERSION="$_dlss_version" -DNITID_DLSS_RUNTIME_DIR= \
    -DNITID_DLSS5_DEV_HELPER_DIR= \
    -DNITID_BUILD_QT=ON -DNITID_REQUIRE_QT=ON \
    -DNITID_BUILD_TESTS=ON \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON -DFETCHCONTENT_SOURCE_DIR_IMGUI="$srcdir/imgui-$_imgui_version"
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

# Everything is installed once (by libnitid, the first package); each app package then takes its own files.
_take() {  # _take <package> <path under / ...>: move from the install into $srcdir/split/<package>
  local pkg=$1 p
  shift
  for p in "$@"; do
    [ -e "$srcdir/install/$p" ] || continue
    mkdir -p "$srcdir/split/$pkg/$(dirname "$p")"
    mv "$srcdir/install/$p" "$srcdir/split/$pkg/$p"
  done
}
_give() {  # _give: the current package's files, and its license
  cp -a "$srcdir/split/$pkgname/." "$pkgdir/"
  install -Dm644 "$srcdir/Nitid-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_libnitid() {
  pkgdesc='Nitid video enhancement engine (NVIDIA RTX): AI upscaling, frame generation, DLSS, subtitles; with the NVIDIA runtime setup scripts'
  # libpipewire, dbus: loaded at run time (screen capture, the screen-capture portal), so namcap can't see them
  depends=(nvidia-utils vulkan-icd-loader ffmpeg libass soundtouch fontconfig libpipewire dbus libgcc libstdc++ glibc bash
           nitid-vfx-runtime)
  optdepends=('nitid-dlss-runtime: DLSS upscaling and DLSS frame generation'
              'v4l2loopback-dkms: the virtual camera (Nitid as a webcam)'
              'v4l2loopback-utils: add a "Nitid Camera" device without reloading the driver'
              'polkit: password prompt to set up the virtual camera'
              'xdg-desktop-portal: enhancing a screen or window (screen capture)'
              'steam: DLSS 5 (runs under Proton)')
  license=(MIT LicenseRef-NVIDIA-RTX-SDK)

  rm -rf "$srcdir/install" "$srcdir/split"
  DESTDIR="$srcdir/install" cmake --install build
  _take nitid usr/bin/nitid usr/share/applications/nitid.desktop usr/share/icons/hicolor/{scalable,512x512,256x256,128x128,64x64,48x48,32x32,24x24,16x16}/apps/nitid.{svg,png} \
    usr/share/doc/nitid/licenses/imgui
  _take nitid-qt usr/bin/nitid-qt usr/share/applications/nitid-qt.desktop usr/share/icons/hicolor/{scalable,512x512,256x256,128x128,64x64,48x48,32x32,24x24,16x16}/apps/nitid-qt.{svg,png}
  _take nitid-cli usr/bin/nitid-cli
  find "$srcdir/install/usr/share" -type d -empty -delete  # the folders the apps' files were taken from

  cp -a "$srcdir/install/." "$pkgdir/"
  # licenses: Nitid's, the shaders' (NIS, FSR 1), and the DLSS SDK's (its loader is compiled into libnitid-dlss.so)
  install -Dm644 "$srcdir/Nitid-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  mv "$pkgdir/usr/share/doc/nitid/licenses/"* "$pkgdir/usr/share/licenses/$pkgname/"
  rmdir "$pkgdir/usr/share/doc/nitid/licenses"
  install -Dm644 "$srcdir/dlss-sdk/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/DLSS-SDK/LICENSE.txt"
}

package_nitid() {
  pkgdesc='Video player that sharpens and smooths video on NVIDIA RTX: AI upscaling, frame generation, DLSS (light on-screen controls)'
  depends=("libnitid=$pkgver" sdl3 vulkan-icd-loader libgcc libstdc++ glibc hicolor-icon-theme)
  _give
  mkdir -p "$pkgdir/usr/share/licenses/$pkgname/imgui"
  mv "$pkgdir/usr/share/doc/nitid/licenses/imgui/"* "$pkgdir/usr/share/licenses/$pkgname/imgui/"
  rm -r "$pkgdir/usr/share/doc"
}

package_nitid-qt() {
  pkgdesc='Video player that sharpens and smooths video on NVIDIA RTX: AI upscaling, frame generation, DLSS (Qt Quick interface)'
  depends=("libnitid=$pkgver" qt6-base qt6-declarative qt6-wayland sdl3 libgcc libstdc++ glibc hicolor-icon-theme)
  _give
}

package_nitid-cli() {
  pkgdesc='Command-line tool for Nitid: export enhanced videos (NVENC), virtual camera, benchmarks, system check'
  depends=("libnitid=$pkgver" libgcc libstdc++ glibc)
  _give
}
