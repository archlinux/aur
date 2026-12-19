# Maintainer: redxherring
# OpenCast (CAST v6.5) out-of-tree kernel plugin for radiance-inference.
# Builds opencast.so against the INSTALLED radiance cmake package (mode A:
# -Dradiance_DIR=/usr/lib/cmake/radiance, rad_add_plugin + auto GPU detection).
# Release bumps (upstream tags every release):
#   1. Set pkgver to the new tag, without its leading v, and _commit to that tag's commit
#   2. Update sha256sums (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -Csf)
_pkgname=RadianceOpenCast
pkgname=radiance-inference-opencast
pkgver=6.5.0
pkgrel=2
pkgdesc="OpenCast CAST-v6.5 kernel plugin, TTC proxy, .ocast CLI for radiance-inference"
arch=('x86_64')
url="https://github.com/Code000-211/RadianceOpenCast"
license=('Apache-2.0')
# HARD PIN: radiance's plugin loader compares rad_plugin_abi_version against its own
# (core/plugin/loader.cpp: "plugin '%s' was built against ABI version %u; this engine is
# version %u -- refused"). radiance 2.11.0 is ABI 52 (abi/rad_abi.h RAD_ABI_VERSION 52u)
# and this .so is compiled against /usr/include/radiance at BUILD time, so it is only
# valid for ABI-52 engines. The related silent failure mode: a build where HIP/ROCm is
# not found produces a host-only opencast.so that installs and loads fine but whose
# reference kernels are refused for serving -- so the HIP toolchain is a makedepends,
# and check() runs the ABI/dlopen test. When radiance bumps RAD_ABI_VERSION, rebuild
# this package against the new headers and bump the pin; do NOT widen it.
# The pin is an exact pkgver match, pkgrel-insensitive (alpm compares epoch:pkgver for
# the '=' modifier), so it is satisfied by 2.11.0-1 and 2.11.0-2 alike -- verified with
# `pacman -T 'radiance-inference=2.11.0'` against a 2.11.0-1 install.
# The engine is also a BUILD-time requirement: find_package(radiance) reads
# /usr/lib/cmake/radiance and the headers under /usr/include/radiance, so it is listed in
# makedepends as well as depends. makepkg -s resolves both arrays, but a build env seeded
# from makedepends only (mkarchroot -m, CI images) would otherwise fail at configure.
# AUR-dep-on-AUR: radiance-inference is itself an AUR package, so a clean-chroot builder
# builds the engine first and serves it from its own local repo; carrying the same
# =2.11.0 pin in both arrays keeps the ABI-52 contract honest on both sides.
depends=('radiance-inference=2.11.0' 'python')
makedepends=('radiance-inference=2.11.0' 'cmake' 'ninja' 'rocm-hip-sdk')
# HIP objects + gcc LTO link silently drops the plugin's exported symbols
# (same stance as the radiance-inference PKGBUILD itself).
options=('!lto')
# Upstream's v6.5.0 tag commit, pinned so the archive URL stays immutable; the archive
# extracts to ${srcdir}/RadianceOpenCast-<commit>. Bump _commit with pkgver.
_commit=4e0b5bf08c81cb739bd2f2f41e8be98f5fac87e9
source=("${_pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz"
        'ocast-test-link-target.patch')
sha256sums=('36158f8e9ed9e5e1537d149917c828a78f2eeaf9ead059629218097433930822'
            'b351baacc89a09fa04a8b972fb16417cb9c7a3f218668fe0d52d40e3c7b1cd28')

# Patch paths are a/CMakeLists.txt, so -p1 resolves inside the extracted tree.
prepare() {
  cd "${_pkgname}-${_commit}"
  patch -p1 -N -i "${srcdir}/ocast-test-link-target.patch"
}

build() {
  cd "${_pkgname}-${_commit}"
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -Dradiance_DIR=/usr/lib/cmake/radiance
  # A silent host-only fallback installs/loads but cannot serve reference kernels.
  if ! grep -q '^OPENCAST_WITH_HIP:BOOL=ON$' build/CMakeCache.txt; then
    echo "HIP/ROCm toolchain not detected — refusing to build a host-only plugin" >&2
    exit 1
  fi
  cmake --build build
}

check() {
  cd "${_pkgname}-${_commit}/build"
  ctest --output-on-failure
}

package() {
  cd "${_pkgname}-${_commit}"
  # rad_add_plugin emits the install rule: -> usr/share/radiance/kernels/opencast.so
  DESTDIR="$pkgdir" cmake --install build --prefix /usr
  # ocast-ttc-proxy (new in v6.4) has no upstream install rule; ship the sidecar.
  install -Dm755 build/ocast-ttc-proxy "$pkgdir/usr/bin/ocast-ttc-proxy"
  install -Dm755 python/ocast_cli.py "$pkgdir/usr/bin/ocast-cli"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
