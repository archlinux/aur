# The whsp command-line client, prebuilt. The source package is `whsp-cli`; whsp-server is never packaged.

pkgname=whsp-cli-bin
pkgver=1.2.0
pkgrel=1
pkgdesc='End-to-end encrypted push notifications from the terminal: send alerts to your phone from scripts, cron and CI (ntfy alternative)'
arch=('x86_64' 'aarch64')
url='https://whsp.dev/'
# PolyForm Strict 1.0.0 with two additional permissions (whsp's LICENSE): no SPDX identifier covers it, so it's installed.
license=('LicenseRef-whsp')
# Runtime: what readelf -d lists as NEEDED (libc, libm, libpthread, librt, libdl: glibc; libgcc_s: libgcc; libz: zlib).
# libcurl and OpenSSL are bundled, not linked. Since 1.2.0 the binary doesn't ask for libcrypt.so.1: no libxcrypt-compat.
depends=('glibc' 'libgcc' 'zlib')
provides=('whsp-cli' 'whsp')
conflicts=('whsp-cli' 'whsp')
options=('!strip' '!debug')

_release="https://github.com/whsp-dev/whsp/releases/download/v${pkgver}"
source_x86_64=("${_release}/whsp-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${_release}/whsp-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('f1102f5454331a4c2db096318ae87aefbedf44c2e9999b1a54bcc9fe2cb95861')
sha256sums_aarch64=('cde5902fca2c6cd5c77553c3e635a94d3a204aff00ec60f03c3b7f6f36b04f35')

package() {
  local target=x64
  [[ ${CARCH} == aarch64 ]] && target=arm64
  install -Dm755 "whsp-${pkgver}-linux-${target}/bin/whsp" "${pkgdir}/usr/bin/whsp"
  # whsp's licence and those of the libraries the binary includes (Kotlin's, OpenSSL, curl, nghttp2), which the archive carries.
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "whsp-${pkgver}-linux-${target}/LICENSE" \
    "whsp-${pkgver}-linux-${target}/THIRD-PARTY-LICENCES.txt"
}
