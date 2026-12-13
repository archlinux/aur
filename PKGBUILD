# Maintainer: agony <27015 at riseup dot net>
# Contributor: hiyuki2578 <tomoka319 at gmail dot com>
# Contributor: Galen Sampson <galen.sampson at gmail dot com>
# Contributor: David Roheim <david dot roheim at gmail dot com>

pkgname=trafficserver
pkgver=10.2.1
pkgrel=1
pkgdesc='Fast, scalable and extensible HTTP/1.1, HTTP/2 and HTTP/3 caching proxy server'
arch=('x86_64' 'aarch64')
url='https://trafficserver.apache.org/'
license=('Apache-2.0')
depends=(
  'brotli'
  'glibc'
  'hwloc'
  'libcap'
  'libgcc'
  'libmaxminddb'
  'libstdc++'
  'libunwind'
  'luajit'
  'ncurses'
  'openssl'
  'pcre2'
  'xz'
  'yaml-cpp'
  'zlib'
  'zstd'
)
makedepends=('cmake' 'ninja')
optdepends=(
  'python-colorama: convert2yaml.py, converts records.config of 9.x to records.yaml'
  'python-jsonschema: convert2yaml.py, converts records.config of 9.x to records.yaml'
  'python-yaml: convert2yaml.py, converts records.config of 9.x to records.yaml'
)
options=('!lto')
backup=(
  'etc/trafficserver/cache.config'
  'etc/trafficserver/hosting.config'
  'etc/trafficserver/ip_allow.yaml'
  'etc/trafficserver/jsonrpc.yaml'
  'etc/trafficserver/logging.yaml'
  'etc/trafficserver/parent.config'
  'etc/trafficserver/plugin.config'
  'etc/trafficserver/records.yaml'
  'etc/trafficserver/remap.config'
  'etc/trafficserver/sni.yaml'
  'etc/trafficserver/socks.config'
  'etc/trafficserver/splitdns.config'
  'etc/trafficserver/ssl_multicert.config'
  'etc/trafficserver/storage.config'
  'etc/trafficserver/strategies.yaml'
  'etc/trafficserver/volume.config'
  'etc/trafficserver/body_factory/default/access#denied'
  'etc/trafficserver/body_factory/default/access#proxy_auth_required'
  'etc/trafficserver/body_factory/default/access#ssl_forbidden'
  'etc/trafficserver/body_factory/default/cache#not_in_cache'
  'etc/trafficserver/body_factory/default/cache#read_error'
  'etc/trafficserver/body_factory/default/connect#all_down'
  'etc/trafficserver/body_factory/default/connect#dns_failed'
  'etc/trafficserver/body_factory/default/connect#failed_connect'
  'etc/trafficserver/body_factory/default/connect#hangup'
  'etc/trafficserver/body_factory/default/default'
  'etc/trafficserver/body_factory/default/interception#no_host'
  'etc/trafficserver/body_factory/default/redirect#moved_permanently'
  'etc/trafficserver/body_factory/default/redirect#moved_temporarily'
  'etc/trafficserver/body_factory/default/request#cycle_detected'
  'etc/trafficserver/body_factory/default/request#invalid_content_length'
  'etc/trafficserver/body_factory/default/request#no_content_length'
  'etc/trafficserver/body_factory/default/request#no_host'
  'etc/trafficserver/body_factory/default/request#scheme_unsupported'
  'etc/trafficserver/body_factory/default/request#syntax_error'
  'etc/trafficserver/body_factory/default/request#uri_len_too_long'
  'etc/trafficserver/body_factory/default/response#bad_response'
  'etc/trafficserver/body_factory/default/response#bad_version'
  'etc/trafficserver/body_factory/default/timeout#activity'
  'etc/trafficserver/body_factory/default/timeout#inactivity'
  'etc/trafficserver/body_factory/default/transcoding#unsupported'
  'etc/trafficserver/body_factory/default/urlrouting#no_mapping'
)
install="${pkgname}.install"
source=(
  "https://downloads.apache.org/${pkgname}/${pkgname}-${pkgver}.tar.bz2"{,.asc}
  "${pkgname}.sysusers"
  "${pkgname}.tmpfiles"
)
sha256sums=('352957dc55cab2dd9accfa6b02f1c827109a6b6bb34607381743dbfb8de3b87f'
            'SKIP'
            'af3895b30462ad7f230a733d07dc8a8b0d3996dc084d909a29fed251504d3319'
            '803233caa576d36e20071350580aa14da37c2079e06064ed60dd8f7d5cab39ce')
validpgpkeys=('894CE665B46B08390F3E6DB1A733550146C06766')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i 's|${CMAKE_INSTALL_PREFIX}/${CONFIG_DEST_PATH}|${CONFIG_DEST_PATH}|' cmake/install_configs.cmake
  sed -i 's|set(CMAKE_INSTALL_RPATH .*|set(CMAKE_INSTALL_RPATH "${CMAKE_INSTALL_FULL_LIBDIR}")|' CMakeLists.txt
  sed -i 's|set(rel_cachedir var/trafficserver)|set(rel_cachedir ${CMAKE_INSTALL_FULL_CACHEDIR})|' CMakeLists.txt
  sed -i 's|/etc/sysconfig/trafficserver|/etc/conf.d/trafficserver|' rc/trafficserver.service.in
}

build() {
  export CFLAGS+=" -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgbase}"
  export CXXFLAGS+=" -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgbase}"
  cmake -B build -S "${pkgname}-${pkgver}" -G Ninja -Wno-author \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib/trafficserver \
    -DCMAKE_INSTALL_LIBEXECDIR=lib/trafficserver/plugins \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc/trafficserver \
    -DCMAKE_INSTALL_LOCALSTATEDIR=/var \
    -DCMAKE_INSTALL_RUNSTATEDIR=/run/trafficserver \
    -DCMAKE_INSTALL_LOGDIR=/var/log/trafficserver \
    -DCMAKE_INSTALL_CACHEDIR=/var/cache/trafficserver \
    -DWITH_USER=trafficserver \
    -DWITH_GROUP=trafficserver \
    -DENABLE_HWLOC=ON \
    -DENABLE_LUAJIT=ON \
    -DENABLE_POSIX_CAP=ON \
    -DENABLE_QUIC=ON \
    -DENABLE_UNWIND=ON \
    -DEXTERNAL_YAML_CPP=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_ImageMagick=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  cd "${pkgname}-${pkgver}"
  # The SysV script, and directories that the tmpfiles entry creates for the
  # trafficserver user; a packaged copy would differ from them on every upgrade
  rm "${pkgdir}/usr/bin/trafficserver"
  rmdir "${pkgdir}"/{run/trafficserver,run,var/log/trafficserver,var/log,var/cache/trafficserver,var/cache,var}
  install -d "${pkgdir}/usr/lib/pkgconfig"
  mv "${pkgdir}/usr/lib/trafficserver/pkgconfig/ts.pc" "${pkgdir}/usr/lib/pkgconfig/"
  rmdir "${pkgdir}/usr/lib/trafficserver/pkgconfig"
  install -Dm644 "${srcdir}/build/rc/trafficserver.service" -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 "${srcdir}/${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  install -Dm644 "${srcdir}/${pkgname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"
  install -Dm755 tools/records/convert2yaml.py -t "${pkgdir}/usr/share/${pkgname}"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
