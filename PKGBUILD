# Maintainer: Puxing Liang <pio@ixcm.org>

# 1.2.0.3 packaging notes:
#   - This is the Deepin system-linked build.  Unlike 1.2.1 (which bundles
#     Qt 5.9.5, QCEF/CEF, VLC and hundreds of 2019 libraries), it uses the
#     system Qt/QCEF/VLC/TagLib stack, so the package is ~13 MB installed.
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
pkgrel=2
pkgdesc="Netease Cloud Music 1.2.0.3 with eapi/login fixes (system Qt/QCEF)"
arch=('x86_64')
url="https://music.163.com/"
license=('custom')
provides=("netease-cloud-music")
conflicts=("netease-cloud-music" "netease-cloud-music-portable")
depends=(
  'qcef'
  # Note: QCEF is UNLISTED from AUR. I have no idea how to relist.
  # See https://tuskede0.top/revive-netease-cloud-music-deepin.
  # TLDR: Clone aur's qcef, and add -DCMAKE_POLICY_VERSION_MINIMUM=3.5 to its PKGBUILD.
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
makedepends=('gcc' 'python3' 'libarchive' 'vlc')
optdepends=('xdg-utils: open external links in the browser')
_debname="netease-cloud-music_1.2.0.3-1_amd64.deb"
source=(
  "${_debname}::https://mirrors.cernet.edu.cn/deepin/apricot/pool/non-free/n/netease-cloud-music/${_debname}"
  'patch.c'
  'ostream_wchar_compat.cpp'
  'netease-cloud-music.bash'
  'apply_patch.py'
  'patch_linux_pack.py'
  'extract_linux_pack.py'
  'rules.json'
)
sha256sums=(
  '5c05c0e27f2f60ecbf6dd5d4d1e842f971a0526588c861e2a55d673ab780aa6b'
  '8a34ef7aace9105bbd955d743f3128e17155cbab1dab2f97851216d5aec5a945'
  '237759da35ad4d1a8d88b53dd51bd745d972c28866131c99a0e4766159e60b32'
  '68d844a36093710bf9393ab61b0819f1923f59ed38dee0f82933fba187151875'
  '1fac8df69041cc990bbd99abb01188f847fa4f4fa0f7963e92e780515e268527'
  '0f338c72b7662398e31dcd6959232983f37de3c116b8dd86f8a242b9bea0bf7f'
  '5fa7dd958b7736c2bc8dca64f709da98902c3ff4661e446c604f0928c2a19069'
  '67f44ab9ab346485938ad8582c06100f992da8049a44d3e9d10d4b99ce5858dd'
)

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
}

package() {
  cd "${srcdir}"
  cp -a --no-preserve=ownership pkgroot/. "${pkgdir}"/
  install -Dm644 pkgroot/usr/share/doc/netease-cloud-music/copyright \
    "${pkgdir}/usr/share/licenses/netease-cloud-music/copyright"
}
