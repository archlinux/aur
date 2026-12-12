# Maintainer: XavierCLL <xavier.corredor.llano (a) gmail.com>
# Contributor: Utsav <aur (a) utsav2 [.] dev>
# Contributor: Tavian Barnes <tavianator@tavianator.com>
# Contributor: Rafał Wyszomirski <m6vuthzbw at mozmail dot com>

## webpage
# https://vpn.mozilla.org

pkgname=mozillavpn
pkgver=2.41.0
pkgrel=2
pkgdesc="Fast, secure, and easy to use VPN from the makers of Firefox"
arch=('x86_64')
url="https://github.com/mozilla-mobile/mozilla-vpn-client"
license=('MPL-2.0')
depends=(
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'org.freedesktop.secrets'
  'polkit'
  'qt6-base'
  'qt6-declarative'
  'qt6-networkauth'
  'qt6-svg'
  'qt6-websockets'
  'wireguard-tools'
)
makedepends=(
  'cargo'
  'cmake'
  'go'
  'ninja'
  'python-yaml'
  'qt6-tools'
  'systemd'
)
install=mozillavpn.install
options=('!lto')

source=("${pkgname}-${pkgver}.tar.gz::https://archive.mozilla.org/pub/vpn/releases/${pkgver}/source/mozillavpn-sources.tar.gz")
sha256sums=('e0d0708c99851fde6c139b35ff187634b36d1b975d9be4bf44d37a3b51d26182')

prepare() {
  local _src="${pkgname}-${pkgver}" _archive

  # Look up the timestamped source in this release's bundle, not in a reused $srcdir.
  _archive=$(bsdtar -tf "${_src}.tar.gz" "${pkgname}_${pkgver}*.orig.tar.gz")
  mkdir -p "${_src}"
  bsdtar -xf "${_archive}" -C "${_src}" --strip-components=1

  # Use Mozilla's bundled udp-over-tcp instead of downloading it from GitHub.
  grep '^udp-over-tcp =' "${_src}/obfuscators/Cargo.toml" |
    sed 's/^/[source]\n/; s/ }/, replace-with = "vendored-sources" }/' >> "${_src}/.cargo/config.toml"
}

build() {
  export CARGO_NET_OFFLINE=true
  local _cmake_options=(
    -S "${pkgname}-${pkgver}"
    -B "build-${pkgver}"
    -G Ninja
    -DCMAKE_BUILD_TYPE=Release
    -DCMAKE_C_FLAGS_RELEASE=-DNDEBUG
    -DCMAKE_CXX_FLAGS_RELEASE=-DNDEBUG
    -DCMAKE_INSTALL_PREFIX='/usr'
    -DLINUX_POLKIT_RULES=others
  )
  cmake "${_cmake_options[@]}"
  cmake --build "build-${pkgver}"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build-${pkgver}"
  install -Dm644 "${pkgname}-${pkgver}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
