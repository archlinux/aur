# Maintainer: Loong-OvO <https://github.com/Loong-OvO>
# Based on the upstream Arch recipe by FengYing1314.
pkgname=fcitx5-wetypex-next
pkgver=3.0.4.702
pkgrel=2
provides=("fcitx5-wetypex=$pkgver")
conflicts=('fcitx5-wetypex' 'fcitx5-wetypex-next-bin')
pkgdesc='WeTypeX-Next native Linux input method for Fcitx5'
url='https://github.com/FengYing1314/WeTypeX-Next'
arch=('x86_64' 'aarch64')
license=('MIT' 'ISC' 'BSD-2-Clause' 'curl' 'Apache-2.0 WITH LLVM-exception')
options=('!debug')
depends=('fcitx5>=5.1.9' 'fcitx5-qt' 'libime>=1.1.15' 'libc++' 'json-c' 'bubblewrap' 'util-linux' 'python' 'python-fonttools' 'python-pillow' 'fontconfig' 'wayland' 'qt6-base' 'qt6-svg' 'qt6-webengine' 'layer-shell-qt' 'wl-clipboard' 'pipewire' 'ffmpeg' 'opencc' 'libnotify' 'polkit')
depends_x86_64=('curl>=8.9' 'libcurl.so')
depends_aarch64=('curl' 'libssl.so' 'libcrypto.so')

makedepends=('rust' 'cmake' 'clang' 'git' 'boost')
makedepends_aarch64=('openssl')
optdepends=('fcitx5-configtool: manage input methods'
            'zenity: update installation dialog when notification actions are unavailable'
            'kdialog: KDE update installation dialog when notification actions are unavailable'
            'qemu-user: original-engine compatibility for CPUs missing required instructions')
install=fcitx5-wetypex.install
source=("${pkgname}-${pkgver}-${pkgrel}.tar.gz::${url}/releases/download/v${pkgver}-${pkgrel}/fcitx5-wetypex-${pkgver}.tar.gz"
        'libkqueue::git+https://github.com/mheily/libkqueue.git#commit=46a3e130f88b0b0742575dcb01d77e336538024b')
sha256sums=('092f198c3bf0fbcd60acad2f03eab0b439983f922531d7b9a32f3b777b5dcf6b' 'SKIP')


source_aarch64=(
  'https://curl.se/download/curl-8.22.0.tar.xz'
  'https://github.com/llvm/llvm-project/releases/download/llvmorg-18.1.8/libcxx-18.1.8.src.tar.xz'
  'https://github.com/llvm/llvm-project/releases/download/llvmorg-18.1.8/libcxxabi-18.1.8.src.tar.xz'
  'https://github.com/llvm/llvm-project/releases/download/llvmorg-18.1.8/cmake-18.1.8.src.tar.xz'
  'https://github.com/llvm/llvm-project/releases/download/llvmorg-18.1.8/runtimes-18.1.8.src.tar.xz'
)
sha256sums_aarch64=('f7ef3ae8a22e521f289803fe93543eb64c329b58aa73a9e224dfd915a2a5f4f7'
  'bdecf90be0072bc720fd5c9c8ab061cdb197edd0c8ad3e170dc3e6bfaa49f388'
  '256c30d724eeb72713bc08ae1692f53aaf4ebe8a1d662c92bf59e69d6c53dce9'
  '59badef592dd34893cd319d42b323aaa990b452d05c7180ff20f23ab1b41e837'
  '9997c2e91e5438e2963306ba5019d85b5384b467535632738d8670ced8f07cb3')

build() {
  local transport_args=(-DWETYPE_BUNDLED_CURL=OFF)
  if [[ "$CARCH" == aarch64 ]]; then
    transport_args=(-DWETYPE_BUNDLED_CURL=ON
      -DFETCHCONTENT_SOURCE_DIR_WETYPEX_CURL="${srcdir}/curl-8.22.0"
      -DFETCHCONTENT_SOURCE_DIR_WETYPEX_LIBCXX="${srcdir}/libcxx-18.1.8.src"
      -DFETCHCONTENT_SOURCE_DIR_WETYPEX_LIBCXXABI="${srcdir}/libcxxabi-18.1.8.src"
      -DFETCHCONTENT_SOURCE_DIR_WETYPEX_CMAKE="${srcdir}/cmake-18.1.8.src"
      -DFETCHCONTENT_SOURCE_DIR_WETYPEX_RUNTIMES="${srcdir}/runtimes-18.1.8.src")
  fi
  cmake -S "${srcdir}/fcitx5-wetypex-${pkgver}" -B "${srcdir}/build" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib -DWETYPE_LAYER_SHELL=ON -DWETYPE_PACKAGE_UPDATES=OFF -DBUILD_TESTING=ON \
    -DFETCHCONTENT_SOURCE_DIR_KQUEUE="${srcdir}/libkqueue" "${transport_args[@]}"
  cmake --build "${srcdir}/build" --parallel "${CMAKE_BUILD_PARALLEL_LEVEL:-2}"
}

check() {
  ctest --test-dir "${srcdir}/build" --no-tests=error --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
  # makepkg resolves SONAME dependencies only for executable ELF files.
  chmod 755 "${pkgdir}/usr/lib/fcitx5-wetypex/locale.so" \
    "${pkgdir}/usr/lib/fcitx5-wetypex/wcwss_bridge.so"
  install -Dm644 "${srcdir}/fcitx5-wetypex-${pkgver}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/fcitx5-wetypex-${pkgver}/NOTICE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 "${srcdir}/fcitx5-wetypex-${pkgver}/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
