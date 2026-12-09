# The whsp command-line client, prebuilt. The source package is `whsp-cli`; whsp-server is never packaged.

pkgname=whsp-cli-bin
pkgver=1.2.0
pkgrel=2
pkgdesc='End-to-end encrypted push notifications from the terminal: send alerts to your phone from scripts, cron and CI (ntfy alternative)'
arch=('x86_64' 'aarch64')
url='https://whsp.dev/'
# PolyForm Strict 1.0.0 with two additional permissions (whsp's LICENSE): no SPDX identifier covers it, so it's installed.
license=('LicenseRef-whsp')
# Runtime: what readelf -d lists as NEEDED (libc, libm, libpthread, librt, libdl: glibc; libgcc_s: libgcc; libz: zlib).
# libcurl and OpenSSL are bundled, not linked. Since 1.2.0 the binary doesn't ask for libcrypt.so.1: no libxcrypt-compat.
# ca-certificates: the bundled curl reads the system's certificates, and every request fails without them.
depends=('glibc' 'libgcc' 'zlib' 'ca-certificates')
provides=('whsp-cli' 'whsp')
conflicts=('whsp-cli' 'whsp')
options=('!strip' '!debug')

_release="https://github.com/whsp-dev/whsp/releases/download/v${pkgver}"
source_x86_64=("${_release}/whsp-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${_release}/whsp-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('5f097b4034b67f796fc4208df693f239d6327b53aff7e764fd4da1909aaccea8')
sha256sums_aarch64=('cbabb05f74cb007e5ec90fffe32229e516d4d17d2a387394e8859a176f349dee')

package() {
  local target=x64
  [[ ${CARCH} == aarch64 ]] && target=arm64
  install -Dm755 "whsp-${pkgver}-linux-${target}/bin/whsp" "${pkgdir}/usr/bin/whsp"
  # whsp's licence and those of the libraries the binary includes (Kotlin's, OpenSSL, curl, nghttp2), which the archive carries.
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "whsp-${pkgver}-linux-${target}/LICENSE" \
    "whsp-${pkgver}-linux-${target}/THIRD-PARTY-LICENCES.txt"
}
