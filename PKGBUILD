# Maintainer: jenrant <jera_aur@protonmail.com>

_pkgname=xemu-libretro
pkgname=xemu-libretro-git
pkgver=0.8.136.r128241.g8c66113be0
pkgrel=1
pkgdesc='Original Xbox emulator core for RetroArch'
arch=('x86_64' 'aarch64')
url='https://github.com/WizzardSK/xemu-libretro'
license=('GPL-2.0-only')
groups=('libretro')
depends=('glib2' 'libgl' 'libretro-core-info' 'libslirp' 'vulkan-icd-loader')
makedepends=('git' 'ninja' 'python' 'pkgconf' 'glib2-devel' 'pixman' 'zlib' 'spirv-tools')
provides=('xemu-libretro')
conflicts=('xemu-libretro')
source=("git+${url}.git#branch=libretro")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf '%s.r%s.g%s' \
    "$(tr -d '\n' < upstream.version | sed 's/-.*//')" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname"
  patch --forward -p1 <<'PATCH'
--- a/meson.build
+++ b/meson.build
@@ -2448,8 +2448,8 @@
         cc.find_library('GenericCodeGen', static: true),
         cc.find_library('SPIRV', static: true),
         cc.find_library('glslang-default-resource-limits', static: true),
-        cc.find_library('SPIRV-Tools', static: true),
-        cc.find_library('SPIRV-Tools-opt', static: true),
+        cc.find_library('SPIRV-Tools', static: false),
+        cc.find_library('SPIRV-Tools-opt', static: false),
       ]
     )
PATCH
}

build() {
  cd "$srcdir/$_pkgname"
  ./configure --extra-cflags="-DXBOX=1 -Wno-error" --target-list=i386-softmmu \
    -Dlibretro=true -Dpipewire=disabled -Db_staticpic=true
  ninja -C build xemu_libretro.so
}

package() {
  install -Dm755 "$srcdir/$_pkgname/build/xemu_libretro.so" \
    "$pkgdir/usr/lib/libretro/xemu_libretro.so"
}
