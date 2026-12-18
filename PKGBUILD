# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from Hy4 flash.
pkgname=mesa-clang-v3-bin
pkgver=25.0.7.2deb13u1
pkgrel=2
pkgdesc="Argonforge Clang-built Mesa for x86-64-v3 (prebuilt)"
arch=('x86_64')
url="https://github.com/argonforge/mesa-builds"
license=('MIT')
# Mesa is built against LLVM 19 (libLLVM.so.19.1); current Arch llvm-libs is newer.
depends=('libdrm' 'libglvnd' 'zlib' 'expat' 'wayland' 'libxcb' 'libx11' 'libxext' 'libxshmfence' 'libxxf86vm' 'libunwind' 'llvm19-libs')
conflicts=('mesa')
provides=('mesa' 'libgl' 'libgles' 'vulkan-mesa-layers' 'vulkan-radeon' 'vulkan-intel' 'vulkan-virtio')
options=('!strip')
source=("mesa-v25.0.7-2+deb13u1-x86-64-v3.tar.zst::https://github.com/argonforge/mesa-builds/releases/download/v25.0.7-2+deb13u1/mesa-v25.0.7-2+deb13u1-x86-64-v3.tar.zst"
        "LICENSE::https://raw.githubusercontent.com/argonforge/mesa-builds/master/LICENSE")
sha256sums=('65ac20a2680cf26def960f64e0ed01d76846dff89ef8f0857ef8d2901aeb51a0'
            '01470cea2f6856abfbdc6702a6e59d390d39804457fb91ed8b8e147c0dd9b701')

prepare() {
  # The upstream tarball is a Debian-style bundle: packages/ contains .deb
  # files. makepkg extracts the outer archive; unpack the .deb payloads here.
  mkdir -p "$srcdir/debroot"
  local deb tmp data
  for deb in "$srcdir"/packages/*.deb; do
    tmp="$(mktemp -d)"
    bsdtar -xf "$deb" -C "$tmp"
    for data in "$tmp"/data.tar.*; do
      bsdtar -xf "$data" -C "$srcdir/debroot"
    done
    rm -rf "$tmp"
  done
}

package() {
  # Debian multiarch library directory -> Arch /usr/lib
  install -d "$pkgdir/usr/lib"
  cp -a "$srcdir/debroot/usr/lib/x86_64-linux-gnu/." "$pkgdir/usr/lib/"

  install -d "$pkgdir/usr/share"
  cp -a "$srcdir/debroot/usr/share/drirc.d" "$pkgdir/usr/share/"
  cp -a "$srcdir/debroot/usr/share/glvnd" "$pkgdir/usr/share/"
  cp -a "$srcdir/debroot/usr/share/vulkan" "$pkgdir/usr/share/"

  # Drop the OpenCL drivers: they additionally require libclang-cpp.so.19.1
  # and libLLVMSPIRVLib.so.19.1 (no Arch/AUR package provides the latter),
  # and Arch ships OpenCL separately as opencl-mesa anyway.
  rm -f "$pkgdir"/usr/lib/libMesaOpenCL.so* "$pkgdir"/usr/lib/libRusticlOpenCL.so*

  # Debian ships a helper for the MESA_overlay Vulkan layer; not needed by
  # the libraries, so leave it out of the package.

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
