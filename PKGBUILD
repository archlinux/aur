# Maintainer: Cláudio "Patola" Sampaio <patola@gmail.com>
#
# Packaged with the permission of Kaon's author, LorenDB.
# Built from upstream's tagged release. Upstream's CMake downloads two things
# at configure time; both are pinned in source=() instead, so the build runs
# offline and every input has a checksum:
#   - ValveFileVDF (header-only VDF parser), through FetchContent;
#   - 20 files of OpenVR's API stub (the SteamVR dashboard tab), through
#     file(DOWNLOAD) into build/_deps/openvr-stub-src, skipped when present.
# Both versions must match the ones in the tag's top-level CMakeLists.txt.

pkgname=kaon
pkgver=0.5.0
pkgrel=1
_vdfver=1.1.1
_openvrver=2.15.6
pkgdesc="Utility for using UEVR and other VR mods with Windows games on Linux"
arch=('x86_64')
url="https://github.com/LorenDB/kaon"
# Kaon: GPL-3.0-only, confirmed by its author (COPYING is the GPLv3 text).
# Compiled in: ValveFileVDF (MIT), OpenVR's API stub (BSD-3-Clause, with
# jsoncpp under MIT), and the Nunito fonts (OFL-1.1).
license=('GPL-3.0-only' 'MIT' 'BSD-3-Clause' 'OFL-1.1')
# qt6-svg: the window icon and logo are SVG, loaded through Qt's SVG plugins.
# unzip: Kaon unpacks every .zip mod with it (bsdtar or python3 otherwise).
# gzip: Kaon runs gunzip to read itch.io receipts.
depends=('glibc' 'gzip' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'qt6-base'
         'qt6-declarative' 'qt6-svg' 'unzip')
# openxr: the OpenXR headers for the WiVRn/Monado headset view. The loader
# itself is opened at run time, only when that view is used.
makedepends=('cmake' 'openxr')
optdepends=('7zip: install OptiScaler, which ships as a .7z archive'
            'openxr: headset view in WiVRn and Monado (OpenXR loader)')

_openvr_files=(
  headers/openvr.h
  src/openvr_api_public.cpp
  src/ivrclientcore.h
  src/jsoncpp.cpp
  src/json/json.h
  src/json/json-forwards.h
  src/vrcore/dirtools_public.cpp
  src/vrcore/dirtools_public.h
  src/vrcore/envvartools_public.cpp
  src/vrcore/envvartools_public.h
  src/vrcore/hmderrors_public.cpp
  src/vrcore/hmderrors_public.h
  src/vrcore/pathtools_public.cpp
  src/vrcore/pathtools_public.h
  src/vrcore/sharedlibtools_public.cpp
  src/vrcore/sharedlibtools_public.h
  src/vrcore/strtools_public.cpp
  src/vrcore/strtools_public.h
  src/vrcore/vrpathregistry_public.cpp
  src/vrcore/vrpathregistry_public.h
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "ValveFileVDF-$_vdfver.tar.gz::https://github.com/TinyTinni/ValveFileVDF/archive/refs/tags/v$_vdfver.tar.gz"
        "openvr-$_openvrver-LICENSE::https://raw.githubusercontent.com/ValveSoftware/openvr/v$_openvrver/LICENSE")
for _f in "${_openvr_files[@]}"; do
  source+=("openvr-$_openvrver-${_f//\//_}::https://raw.githubusercontent.com/ValveSoftware/openvr/v$_openvrver/$_f")
done
unset _f
sha256sums=('8d5218d8da0abeb960b98aaf81c6a572d1a74c1c6f1291fe2c1116db62d3c5dd'
            'de16a199c535c3b49f2aa0bd17e3154e02b32fa7b0949053ba6d981f8c32197f'
            'f56ff606104d4ef18e617921a75c73ad73b5a1a1d70c69590c29de16919e04ad'
            '1e6ed57199896cc1f7c5484e50fa18955e97be15be690beb28d998c877ead7fd'
            'fcad852f6b8caba8e4285067ea3f0430f0e5be22ffc42133a8d6bb6b73d9bede'
            '07c8ce981a59fb7cd1dc30572f0c9972d98e6275e95527f0f7a74a18bc0cf846'
            'bd8df7509444c8ac9bcc0559e1ae28dfb20f614a14155cdd3807987be224f091'
            'dc678ddb2f21936f7e778a90b4579150dfb198a7d9adff5da0de789297757c71'
            '74a06407028e0d79735d4199f194f4b83df123153610e521a0305ce25a84e664'
            'ee39fa2e8739e916edd71566e22b64108c78d6841b09190cd03593960120adca'
            'd15d3c6e6c7b7fc62f7b46e93fb5214bc8fe7ad6a0dfdbc42cda9890e1735188'
            '732c976825872e951117c4cea746b553c6455eca924efe47b3de5437b56c7516'
            '2fc540cb1c970e2d0cacbadeadde46dbb7a0173507144f0807cd26c2d00b51a2'
            '14aa5017f57e0cb8e961de082f6bdb74ff71ccc2ce13ca1dea0bc59fbb81cfc3'
            '84c01d425383973210978452d0f8873f3eb181bdf04a34a5b26c09bc7821d7ae'
            '8f44b220f25e9ffbb3b7b8318f2b0fb29cc7930f8eb7f1acd3788193c7f346f0'
            'd958ca6a900baae9392c2ce69fc00b980d3f012566010080d791495c6fa67460'
            '10d7a72e6eb8fa3100f8b3dcb0960be064df0b80adedfee6d241e568934f1fd0'
            '28854bffca6a8621c8be2059d206a38f888d5195b7600c5ef1b1266dda73e5ca'
            'c4c754836bed626264df036e3e78146f8a6f86ade61af1a83a486878c7b2161b'
            '34a2b9445522008df991cb57c7e9a987f5c0d4ea853cbe745a43842bb71100b5'
            'ae4c3876493a968d06d0dd6012f3158586fded8c4c38ec2a30a132e5b5d13f39'
            '9742a132b1a1287abd8157ef19ad8e022fe0899f6921a25b388ba2ae1e8656b3')

prepare() {
  # A new Kaon may pin other versions or more files. Stop rather than build
  # with the wrong ones, or let CMake download a file nothing checks.
  local _cml="$pkgname-$pkgver/CMakeLists.txt" _f
  if ! grep -qF "ValveFileVDF/archive/refs/tags/v$_vdfver.tar.gz" "$_cml" ||
     ! grep -qF "set(OPENVR_VERSION v$_openvrver)" "$_cml" ||
     [[ "$(sed -n '/^set(OPENVR_FILES/,/)/{s/^set(OPENVR_FILES//;s/)$//;s/^[[:space:]]*//;/./p}' "$_cml")" \
        != "$(printf '%s\n' "${_openvr_files[@]}")" ]]; then
    echo "$_cml pins other ValveFileVDF/OpenVR versions or files: update the PKGBUILD" >&2
    return 1
  fi

  # Put the OpenVR stub where Kaon's CMakeLists.txt looks before downloading.
  for _f in "${_openvr_files[@]}"; do
    install -Dm644 "openvr-$_openvrver-${_f//\//_}" "build/_deps/openvr-stub-src/$_f"
  done
}

build() {
  cmake -S "$pkgname-$pkgver" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DFETCHCONTENT_SOURCE_DIR_VALVEFILEVDF="$srcdir/ValveFileVDF-$_vdfver" \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  # ValveFileVDF's install rules come along through FetchContent: its header
  # and CMake config. It is compiled into kaon, so they don't belong here.
  rm -r "$pkgdir/usr/include" "$pkgdir/usr/cmake"

  install -Dm644 "ValveFileVDF-$_vdfver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ValveFileVDF"
  install -Dm644 "openvr-$_openvrver-LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.openvr"
  install -Dm644 "$pkgname-$pkgver/src/qml/fonts/OFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/OFL.Nunito.txt"
  install -Dm644 "$pkgname-$pkgver/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
}
