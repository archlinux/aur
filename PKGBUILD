# Maintainer: Puxing Liang <pio@ixcm.org>

# 1.2.0.3 packaging notes:
#   - This is the Deepin system-linked build.  Unlike 1.2.1 (which bundles
#     Qt 5.9.5, QCEF/CEF, VLC and hundreds of 2019 libraries), it uses the
#     system Qt/VLC/TagLib stack plus a QCEF 1.1.8 built from source here, so
#     the package no longer depends on the unlisted qcef AUR package.
#   - The official binary reports version 1.2.0.0408 (not 1.2.0.3) and was
#     compiled against Qt 5.11.  Modern Arch provides Qt 5.15; QCEF must be
#     built against the same Qt (its private shortcutMap offset is version
#     dependent; see README.md).
#   - qcef 1.1.8 currently references _ZlsRSoPKw, an old libstdc++ wide
#     ostream operator.  A small preloaded compat library supplies it; see
#     ostream_wchar_compat.cpp.
#   - The app links libtag.so.1 (taglib1), while VLC 3.0.24's taglib plugin
#     is built against libtag.so.2.  Without isolation, the plugin's TagLib
#     symbols bind to the app's old libtag.so.1 and playback crashes in
#     TagLib::RefCounter.  libnetease-patch.so intercepts VLC plugin dlopen()
#     calls and adds RTLD_DEEPBIND (see patch.c).
pkgname=netease-cloud-music-deepin-patched
pkgver=1.2.0.3
pkgrel=5
pkgdesc="Netease Cloud Music 1.2.0.3 with eapi/login fixes (system Qt, bundled QCEF)"
arch=('x86_64')
url="https://music.163.com/"
license=('custom')
provides=("netease-cloud-music")
conflicts=("netease-cloud-music" "netease-cloud-music-portable")
depends=(
  'gconf'
  'nss'
  'libpulse'
  'qt5-base'
  'qt5-declarative'
  'qt5-webchannel'
  'qt5-x11extras'
  'qt5-svg'
  'vlc'
  'taglib1'
  'sqlite'
  'glib2'
  'freetype2'
  'fontconfig'
  'zlib'
  'libx11'
  'libxext'
  'libxtst'
  'libxss'
  'gtk2'
  'gtk3'
)
makedepends=('gcc' 'python3' 'libarchive' 'vlc' 'cmake' 'qt5-tools')
optdepends=('xdg-utils: open external links in the browser')
_qcefver=1.1.8
_cef_binary_commit=059a0c9cef4e289a50dc7a2f4c91fe69db95035e
_debname="netease-cloud-music_1.2.0.3-1_amd64.deb"
source=(
  "${_debname}::https://mirrors.cernet.edu.cn/deepin/apricot/pool/non-free/n/netease-cloud-music/${_debname}"
  'patch.c'
  'ostream_wchar_compat.cpp'
  'netease-cloud-music.bash'
  'qt-scale-detect.sh'
  'apply_patch.py'
  'patch_linux_pack.py'
  'extract_linux_pack.py'
  'rules.json'
  "qcef-${_qcefver}.tar.gz::https://github.com/martyr-deepin/qcef/archive/${_qcefver}.tar.gz"
  "cef-binary-${_cef_binary_commit}.zip::https://github.com/martyr-deepin/cef-binary/archive/${_cef_binary_commit}.zip"
  'remove_Werror.patch'
  'chrome-sandbox_override.patch'
)
sha256sums=(
  '5c05c0e27f2f60ecbf6dd5d4d1e842f971a0526588c861e2a55d673ab780aa6b'
  '8a34ef7aace9105bbd955d743f3128e17155cbab1dab2f97851216d5aec5a945'
  '237759da35ad4d1a8d88b53dd51bd745d972c28866131c99a0e4766159e60b32'
  '71ce5268b2348fb3e0fd7b7966b7d508cccfe2a2cd2f458bdd1ac9919741b825'
  '5168fcddee26a21cedd45de6536e2902c9638c9d3da49d6c4bac92fcb660bde4'
  '1fac8df69041cc990bbd99abb01188f847fa4f4fa0f7963e92e780515e268527'
  '0f338c72b7662398e31dcd6959232983f37de3c116b8dd86f8a242b9bea0bf7f'
  '5fa7dd958b7736c2bc8dca64f709da98902c3ff4661e446c604f0928c2a19069'
  '1a4a3ef3cd2291902af882e797051f6709122c25e61d0af5cc62c90812b7b5e7'
  '7e16c9166251f0c74a585dccb8fdca572274b948128eb6a607d4ef866c771ebf'
  'b92acdac2bbdf0f0ba39d39fd2a2d2db4fa7de72259a1ecd1ac348c53a895af3'
  '6e8ff7d69536a2675b4f6fc7212a9d71d4464911b53ea3a73ecb0378992529be'
  '4cba73a49fa8dff4874654a8518af941b3d9df0f2b29f0fbce98f8b38b93e92d'
)

prepare() {
  cd "${srcdir}"

  # Prepare QCEF the same way as the standalone qcef PKGBUILD: place the
  # matching cef-binary tree under its source and apply the two CMake fixes.
  # QCEF was unlisted on AUR. Previous version uses that unlisted package.
  # See comments in https://zhuanlan.zhihu.com/p/2120170254559199930
  rm -rf "qcef-${_qcefver}/cef"
  mv "cef-binary-${_cef_binary_commit}" "qcef-${_qcefver}/cef"
  patch "qcef-${_qcefver}/cef/cmake/cef_variables.cmake" < remove_Werror.patch
  patch "qcef-${_qcefver}/src/CMakeLists.txt" < chrome-sandbox_override.patch
}

build() {
  cd "${srcdir}"

  # VLC fixes: FLAC Content-Type workaround, RTLD_DEEPBIND for VLC's TagLib
  # plugin (libtag.so.1 vs libtag.so.2 ABI conflict), and environment cleanup
  # for child processes (xdg-open etc.).  The system VLC headers are supplied
  # by libvlc, a dependency of vlc.
  cc -O2 -fPIC -shared -I /usr/include/vlc/plugins/ -o libnetease-patch.so patch.c

  # qcef 1.1.8 references the old global wchar_t ostream operator which
  # modern libstdc++ no longer exports.  Installing the missing symbol in a
  # preloaded library lets the unmodified system libqcef load.
  g++ -O2 -fPIC -shared -std=c++17 -Wno-deprecated-declarations \
    -o libnetease-ostream-compat.so ostream_wchar_compat.cpp

  rm -rf pkgroot
  mkdir -p pkgroot

  # makepkg extracts the .deb (an ar archive) into ${srcdir} as
  # data.tar.xz/control.tar.xz.  Keep an explicit fallback for direct use.
  if [[ ! -f data.tar.xz ]]; then
    bsdtar -xf "${_debname}" data.tar.xz
  fi
  tar --no-same-owner -xf data.tar.xz -C pkgroot

  # Keep the 1.2.1-compatible layout: the real binary lives under /opt and
  # /usr/bin/netease-cloud-music is a launcher symlink.  The launcher selects
  # X11/XWayland and sets up the two preload helpers.
  local appdir="pkgroot/opt/netease/netease-cloud-music"
  install -d "${appdir}"
  mv pkgroot/usr/bin/netease-cloud-music "${appdir}/netease-cloud-music"
  install -Dm755 netease-cloud-music.bash "${appdir}/netease-cloud-music.bash"
  install -Dm755 qt-scale-detect.sh "${appdir}/qt-scale-detect.sh"
  install -Dm755 libnetease-patch.so "${appdir}/libnetease-patch.so"
  install -Dm755 libnetease-ostream-compat.so "${appdir}/libnetease-ostream-compat.so"
  ln -s /opt/netease/netease-cloud-music/netease-cloud-music.bash \
    pkgroot/usr/bin/netease-cloud-music

  # Native key blob + embedded core.js rules.  This is idempotent and
  # verifies key=ok / js=ok itself; a failure aborts the build.
  python3 apply_patch.py \
    --in  "${appdir}/netease-cloud-music" \
    --out "${appdir}/netease-cloud-music" \
    --rules rules.json \
    --report patch-report.txt

  # Build QCEF against the system Qt.  Install it into a private prefix inside
  # the application directory so this package neither needs nor conflicts with
  # a system-wide qcef package.
  rm -rf build-qcef
  cmake -S "qcef-${_qcefver}" -B build-qcef \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_INSTALL_PREFIX=/opt/netease/netease-cloud-music \
    -DQCEF_INSTALL_PATH=/opt/netease/netease-cloud-music/lib \
    -DCMAKE_C_FLAGS="-ffile-prefix-map=${srcdir}=." \
    -DCMAKE_CXX_FLAGS="-ffile-prefix-map=${srcdir}=." \
    -DCMAKE_BUILD_TYPE=Release
  make -C build-qcef -j"$(nproc)"
}

package() {
  cd "${srcdir}"
  cp -a --no-preserve=ownership pkgroot/. "${pkgdir}"/
  install -Dm644 pkgroot/usr/share/doc/netease-cloud-music/copyright \
    "${pkgdir}/usr/share/licenses/netease-cloud-music/copyright"

  # Install the private QCEF tree: libqcef.so* in lib/ and CEF resources in
  # lib/qcef/.  Headers and pkg-config files are for development only.
  make -C build-qcef DESTDIR="${pkgdir}" install
  rm -rf "${pkgdir}/opt/netease/netease-cloud-music/include" \
    "${pkgdir}/opt/netease/netease-cloud-music/lib/pkgconfig"
}
