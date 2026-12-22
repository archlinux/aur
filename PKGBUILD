# Maintainer: redxherring
# OpenCast out-of-tree plugin for radiance-inference.
# Bumps: edit update.conf, then ./update.sh (or ./update.sh --apply).
_pkgname=RadianceOpenCast
pkgname=radiance-inference-opencast
pkgver=6.5.0
pkgrel=5
pkgdesc="OpenCast CAST-v6.5 kernel plugin, TTC proxy, .ocast CLI for radiance-inference"
arch=('x86_64')
url="https://github.com/Code000-211/RadianceOpenCast"
license=('Apache-2.0')
# Exact = pin (pkgrel-insensitive).
depends=('radiance-inference=2.12.1' 'python')
makedepends=('radiance-inference=2.12.1' 'cmake' 'ninja' 'rocm-hip-sdk')
options=('!lto')
install=${pkgname}.install
_commit=4e0b5bf08c81cb739bd2f2f41e8be98f5fac87e9
source=("${_pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz"
        'ocast-test-link-target.patch'
        'radiance.yaml')
sha256sums=('36158f8e9ed9e5e1537d149917c828a78f2eeaf9ead059629218097433930822'
            'b351baacc89a09fa04a8b972fb16417cb9c7a3f218668fe0d52d40e3c7b1cd28'
            '1d244fecca1be75d977e48edce295abd55e8bef3ea44eb57b3deba893c18d099')

prepare() {
  cd "${_pkgname}-${_commit}"
  patch -p1 -N -i "${srcdir}/ocast-test-link-target.patch"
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
  cmake --build build
}

check() {
  cd "${_pkgname}-${_commit}/build"
  ctest --output-on-failure
}

package() {
  cd "${_pkgname}-${_commit}"
  DESTDIR="$pkgdir" cmake --install build --prefix /usr
  install -Dm755 build/ocast-ttc-proxy "$pkgdir/usr/bin/ocast-ttc-proxy"
  install -Dm755 python/ocast_cli.py "$pkgdir/usr/bin/ocast-cli"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/radiance.yaml" "${pkgdir}/usr/share/doc/${pkgname}/radiance.yaml"
}
