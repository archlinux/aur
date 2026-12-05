# Maintainer: Miyu <miyu at miyuushi dot space>
# Contributor: Caleb Maclennan <caleb at alerque dot com>
# SPDX-License-Identifier: 0BSD

pkgname=quickshell-qocr
pkgver=0.3.2
pkgrel=1
pkgdesc='Quickshell with the Qt WebEngine startup fix needed by qocr'
arch=('x86_64')
url='https://git.outfoxxed.me/quickshell/quickshell'
_commit=4f508be500dea6e5732cc3d50382a0048b17e7b1
license=('LGPL-3.0-only')
depends=('glibc' 'hicolor-icon-theme' 'libdrm' 'libgcc' 'libglvnd' 'libpipewire'
         'libstdc++' 'libxcb' 'mesa' 'pam' 'polkit' 'qt6-base' 'qt6-declarative'
         'qt6-svg' 'qt6-wayland' 'wayland')
makedepends=('cli11' 'cmake' 'ninja' 'qt6-shadertools' 'spirv-tools'
             'vulkan-headers' 'wayland-protocols')
provides=("quickshell=$pkgver")
conflicts=('quickshell')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        'webengine-argv.patch')
sha256sums=('f14115a73c9fff6aa6399f924b632e88c3ce2cead2657f814a7825341f35baad'
            '5ac19819b1f92d5a49845aeb35caa69ad3ab3fc8226c58a9627278ba6f95238c')

prepare() {
  cd quickshell
  patch -Np1 -i "$srcdir/webengine-argv.patch"
}

build() {
  # Quickshell embeds CMAKE_CXX_FLAGS in its build diagnostics. Set the
  # prefix map as a directory compile option so that path is not embedded.
  printf 'add_compile_options("-ffile-prefix-map=%s=.")\n' "$srcdir" \
    > "$srcdir/qocr-prefix-map.cmake"
  cmake -S quickshell -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_PROJECT_INCLUDE="$srcdir/qocr-prefix-map.cmake" \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DINSTALL_QML_PREFIX=lib/qt6/qml \
    -DGIT_REVISION="$_commit" \
    -DDISTRIBUTOR='Arch Linux (quickshell-qocr)' \
    -DUSE_JEMALLOC=OFF \
    -DCRASH_HANDLER=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    quickshell/LICENSE quickshell/LICENSE-GPL
}
