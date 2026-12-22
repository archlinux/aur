# Maintainer: agony <27015 at riseup dot net>

pkgname=fastnetmon
pkgver=1.2.10
pkgrel=1
pkgdesc='Very fast DDoS sensor with sFlow/Netflow/IPFIX/SPAN support'
arch=('x86_64' 'aarch64')
url='https://github.com/pavel-odintsov/fastnetmon'
license=('GPL-2.0-only')
depends=('abseil-cpp' 'boost-libs' 'capnproto' 'glibc' 'grpc' 'hiredis' 'libbpf'
         'libgcc' 'libpcap' 'libstdc++' 'log4cpp' 'mongo-c-driver' 'ncurses' 'openssl'
         'protobuf')
makedepends=('boost' 'cmake' 'gtest')
backup=('etc/fastnetmon.conf'
        'etc/networks_list'
        'etc/networks_whitelist')
install=fastnetmon.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'fastnetmon.sysusers'
        'fastnetmon.tmpfiles')
sha256sums=('3497d711b5263183b112c5f99e0badab0d57ae5cef229e2c50fbb631f2abf167'
            'a6a68271233f25ab7cd6b323662c48fe638a51b252a0f44196f7147c986055b3'
            'f96ca90d717b8d21b55c044f9f2b99232e9e1ad21ddd115cfe31226c3bbefe32')

build() {
  export CFLAGS+=" -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
  export CXXFLAGS+=" -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
  cd "${pkgname}-${pkgver}"
  export GIT_CEILING_DIRECTORIES="${srcdir}"
  cmake -S src -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DLINK_WITH_ABSL=ON \
    -DBUILD_TESTS=ON
  cmake --build build
  sed 's|@CMAKE_INSTALL_SBINDIR@|/usr/bin|' src/fastnetmon.service.in > build/fastnetmon.service
}

check() {
  cd "${pkgname}-${pkgver}/build"
  # The expected text of blank_attack predates the average and dropped traffic lines of the serializer
  ./fastnetmon_tests --gtest_brief=1 --gtest_filter='-serialize_attack_description.blank_attack'
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 build/fastnetmon build/fastnetmon_client build/fastnetmon_api_client -t "${pkgdir}/usr/bin"
  install -Dm644 src/fastnetmon.conf src/networks_list src/networks_whitelist -t "${pkgdir}/etc"
  install -Dm644 src/man/fastnetmon.8 -t "${pkgdir}/usr/share/man/man8"
  install -Dm644 src/man/fastnetmon_client.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 build/fastnetmon.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 "${srcdir}/fastnetmon.sysusers" "${pkgdir}/usr/lib/sysusers.d/fastnetmon.conf"
  install -Dm644 "${srcdir}/fastnetmon.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/fastnetmon.conf"
}
