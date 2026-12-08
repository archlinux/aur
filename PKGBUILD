# Maintainer: Byeonghoon Yoo <bh322yoo gmail com>
# Contributor: Byeonghoon Yoo <bh322yoo gmail com>

_pkgname=openvpn3-linux
pkgname=openvpn3-git
pkgver=27.r79.g1017fbe
pkgrel=1
pkgdesc='OpenVPN 3 Linux client'
arch=('x86_64' 'aarch64')
provides=("openvpn3=${pkgver}")
conflicts=('openvpn3')
url="https://codeberg.org/OpenVPN/$_pkgname"
license=('AGPL-3.0-only')
depends=(
  'jsoncpp>=0.10.5' 'libcap-ng>=0.7.5' 'lz4>=1.8.4' 'util-linux-libs>=2.23.2' 'openssl>=1.0.2'
  'protobuf' 'python-dbus' 'python-gobject' 'python-systemd' 'tinyxml2>=2.1.0' 'libnl>=3.2.29'
  'fmt' 'gdbuspp>=4'
)
optdepends=(
  'polkit>=0.105: for systemd-resolved integration'
  'repkg: Automatically rebuild the package on dependency updates'
)
makedepends=(
  'git' 'python-docutils' 'python-jinja' 'meson'
)
checkdepends=('dbus')
source=(
  "git+https://codeberg.org/OpenVPN/$_pkgname.git"
  "git+https://github.com/OpenVPN/openvpn3.git"
  "git+https://github.com/chriskohlhoff/asio.git"
  'openssl4.patch'
  'openvpn3.rule'
  'sysusers-openvpn3.conf'
)
sha256sums=(
  'SKIP'
  'SKIP'
  'SKIP'
  'c5e72a7763057bdc2dd89d7c72c3625d1faa4da79782c95734516ae7c4704f94'
  'ec0b8e28ae77b4b074d3eb8a084626e6dcfc587a07bef5d53fe1c6e160c0fc01'
  '045e914bb6fff5a082314dfc805bb511c9a80170619fa1e94a07825fa977c90a'
)
install=openvpn3-git.install

pkgver() {
  cd "${_pkgname}"
  git describe --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  meson subprojects download --sourcedir="${_pkgname}"
  cd "${_pkgname}"
  git submodule init
  git config submodule.openvpn3-core.url "$srcdir/openvpn3"
  git config submodule.asio.url "$srcdir/asio"
  git -c protocol.file.allow=always submodule update --force
  if ! git -C openvpn3-core merge-base --is-ancestor 28469efe3ae770268b2b5c6aa607ed1489e101f0 HEAD; then
    git -C openvpn3-core apply "$srcdir/openssl4.patch"
  fi
}

build() {
  arch-meson \
    --auto-features auto \
      "${_pkgname}" \
      _builddir \
    -Dtest_programs=disabled \
    -Dunit_tests=disabled
  meson compile -C _builddir
}

check() {
  arch-meson \
    --auto-features auto \
      "${_pkgname}" \
      _builddir \
    -Dtest_programs=enabled \
    -Dunit_tests=enabled
  meson compile -C _builddir
  dbus-run-session -- bash -c '
    export DBUS_SYSTEM_BUS_ADDRESS="$DBUS_SESSION_BUS_ADDRESS"
    exec meson test -C _builddir --print-errorlogs
  '
}

package() {
  meson install -C _builddir --destdir "$pkgdir"
  install -Dm644 "openvpn3.rule" "$pkgdir/etc/repkg/rules/system/${pkgname}.rule"
  install -Dm644 "sysusers-openvpn3.conf"  "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
}
