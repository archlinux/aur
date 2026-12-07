# Maintainer: Dimariqe
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: Giancarlo Razzolini <grazzolini@archlinux.org>
# Contributor: Sven-Hendrik Haase <svenstaro@archlinux.org>
# Contributor: Samuel "scrufulufugus" Monson <smonson@irbash.net>
# Contributor: PedroHLC <root@pedrohlc.com>

# gamescope with the patch set Polaris (https://github.com/papi-ux/polaris)
# carries for its Gamescope Stream mode: the pointer and 10-bit HDR in the
# PipeWire capture. Recipe follows Arch's extra/gamescope.

pkgname=gamescope-polaris
_pkgname=gamescope
pkgver=3.17.1
pkgrel=1
pkgdesc='SteamOS session compositing window manager, with the Polaris streaming patches (cursor and HDR in the PipeWire capture)'
arch=(x86_64)
url=https://github.com/papi-ux/polaris
license=(
  BSD-2-Clause
  BSD-3-Clause
  LicenseRef-Reshade
)
depends=(
  glibc
  libstdc++
  libgcc
  lcms2
  libavif
  libcap.so
  libdecor
  libdrm
  libei
  libinput
  libpipewire-0.3.so
  libx11
  libxcb
  libxcomposite
  libxcursor
  libxdamage
  libxext
  libxfixes
  libxi
  libxkbcommon.so
  libxmu
  libxrender
  libxres
  libxtst
  libxxf86vm
  luajit
  pixman
  sdl2
  seatd
  systemd-libs
  vulkan-icd-loader
  wayland
  xcb-util-errors
  xcb-util-wm
  xorg-server-xwayland
)
makedepends=(
  benchmark
  cmake
  git
  glslang
  meson
  ninja
  vulkan-headers
  wayland-protocols
  catch2
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
source=(
  "git+https://github.com/ValveSoftware/gamescope.git#tag=${pkgver}"
  git+https://gitlab.freedesktop.org/emersion/libdisplay-info.git
  git+https://gitlab.freedesktop.org/emersion/libliftoff.git
  git+https://github.com/ValveSoftware/openvr.git
  git+https://github.com/Joshua-Ashton/reshade.git
  git+https://github.com/KhronosGroup/SPIRV-Headers.git
  git+https://github.com/Joshua-Ashton/vkroots.git
  git+https://gitlab.freedesktop.org/wlroots/wlroots.git
  10-pipewire-offer-10-bit-BT2020-PQ.patch
  11-pipewire-composite-cursor.patch
  12-polaris-stamp-version-polhdrN.patch
  02-headless-hdr-colorimetry.patch
  03-pipewire-prefer-dmabuf.patch
  06-prefer-discrete-gpu-2217.patch
)
sha256sums=('9f19c0607cb639b1502d0bd90209f1b17e4ec4db09b02c7c8d0bf3a490308d1b'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'd830ab84d2d054bf9f69a1c65a84cad80af134d8027be274107a338305835af3'
            'cc9eb6c88574f48043c155b73ac79c28491a62506ed180443f735acb199edcac'
            '313c5a5cee15c19248e6c1b18fc4944ace6138560ef7899fa3ecf983dda9fbd1'
            '504d15fbc74ded10badc833b15909f0a1a0b36f4d5009ef345f87c80e7f3cc25'
            '330ec35edaf5c5ca0a3f43ea54a2102d5e442021d8210cdc1a1a9c0d25bdd8c7'
            'd516d51200c649c3d84d79b96ac9e0bc2d299ea00f538efaaf62364df9dae217')

prepare() {
  cd ${_pkgname}

  meson subprojects download

  for submodule in src/reshade subprojects/{libdisplay-info,libliftoff,openvr,vkroots,wlroots} thirdparty/SPIRV-Headers; do
    git submodule init ${submodule}
    git config submodule.${submodule}.url ../${submodule##*/}
  done
  git -c protocol.file.allow=always submodule update

  # Order matters: it is the one Polaris's nix/packages/gamescope-polaris uses.
  local patch
  for patch in \
    10-pipewire-offer-10-bit-BT2020-PQ.patch \
    11-pipewire-composite-cursor.patch \
    12-polaris-stamp-version-polhdrN.patch \
    02-headless-hdr-colorimetry.patch \
    03-pipewire-prefer-dmabuf.patch \
    06-prefer-discrete-gpu-2217.patch; do
    echo "Applying ${patch}"
    patch -Np1 -i "${srcdir}/${patch}"
  done
}

build() {
  arch-meson ${_pkgname} build \
    -Dforce_fallback_for=glm,stb,libdisplay-info,libliftoff,vkroots \
    -Dpipewire=enabled
  meson compile -C build
}

package() {
  DESTDIR="${pkgdir}" meson install -C build \
    --skip-subprojects
  install -Dm 644 ${_pkgname}/LICENSE -t "${pkgdir}"/usr/share/licenses/${pkgname}/
}

# vim: ts=2 sw=2 et:
