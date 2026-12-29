# Maintainer: redxherring
# OpenCast out-of-tree plugin for radiance-inference.
# Bumps: edit update.conf, then ./update.sh (or ./update.sh --apply).
_pkgname=RadianceOpenCast
pkgname=radiance-inference-opencast
pkgver=7.0.0
pkgrel=2
pkgdesc="OpenCast v7 kernel plugin, opencast_tap, TTC proxy, .ocast CLI for radiance-inference"
arch=('x86_64')
url="https://github.com/Code000-211/RadianceOpenCast"
license=('Apache-2.0')
# Exact = pin (pkgrel-insensitive).
depends=('radiance-inference=2.14.0' 'python')
makedepends=('radiance-inference=2.14.0' 'cmake' 'ninja' 'rocm-hip-sdk')
options=('!lto')
install=${pkgname}.install
_commit=2c28fb31137d5d88e3ea9e16256496a0de687dcd
source=("${_pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz"
        'ocast-test-link-target.patch'
        'ocast-tap-link-target.patch'
        'ocast-tap-info-fallback.patch'
        'radiance.yaml')
sha256sums=('8c4a8b53e40528498212313d7dfe491272224e97036bc8478fd61d33d3460a21'
            'b351baacc89a09fa04a8b972fb16417cb9c7a3f218668fe0d52d40e3c7b1cd28'
            '8333a843209e3b118b0dc2221aeb050924ed47eb70cb1a50b3904fa368089723'
            '424bfc8ab2df286fd3f7f26543ac85122e3f68a3d20ebfdc26b61dd70125876e'
            '610ad1bc162e14cdc2db45b7047aece93249243363f6de0a0d788fefd90110d7')

prepare() {
  cd "${_pkgname}-${_commit}"
  patch -p1 -N -i "${srcdir}/ocast-test-link-target.patch"
  patch -p1 -N -i "${srcdir}/ocast-tap-link-target.patch"
  patch -p1 -N -i "${srcdir}/ocast-tap-info-fallback.patch"
}

build() {
  cd "${_pkgname}-${_commit}"
  # RADIANCE_DIR_OVERRIDE: extracted SDK only; install home stays /usr/share/radiance.
  local radiance_dir="${RADIANCE_DIR_OVERRIDE:-/usr/lib/cmake/radiance}"
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -Dradiance_DIR="$radiance_dir" \
    -DRADIANCE_HOME=/usr/share/radiance \
    -DRAD_PLUGIN_INSTALL_HOME=/usr/share/radiance
  if ! grep -q '^OPENCAST_WITH_HIP:BOOL=ON$' build/CMakeCache.txt; then
    echo "HIP/ROCm toolchain not detected — refusing to build a host-only plugin" >&2
    exit 1
  fi
  if ! grep -q '^OPENCAST_BUILD_TAP:BOOL=ON$' build/CMakeCache.txt; then
    echo "OPENCAST_BUILD_TAP not enabled — refusing to build without opencast_tap.so" >&2
    exit 1
  fi
  cmake --build build
  test -f build/opencast_tap.so || { echo "opencast_tap.so missing after build" >&2; exit 1; }
}

check() {
  cd "${_pkgname}-${_commit}/build"
  ctest --output-on-failure
}

package() {
  cd "${_pkgname}-${_commit}"
  DESTDIR="$pkgdir" cmake --install build --prefix /usr
  install -Dm755 build/opencast_tap.so "$pkgdir/usr/share/radiance/kernels/opencast_tap.so"
  install -Dm755 build/ocast-ttc-proxy "$pkgdir/usr/bin/ocast-ttc-proxy"
  install -Dm755 python/ocast_cli.py "$pkgdir/usr/bin/ocast-cli"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/radiance.yaml" "${pkgdir}/usr/share/doc/${pkgname}/radiance.yaml"
}
