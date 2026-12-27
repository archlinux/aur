# Maintainer: Agil Mammadov <mammadovagil@proton.me>

pkgname=foundation-bin
pkgver=1.7.3
pkgrel=1
pkgdesc="Compiled programming language with declarative services, routes and contracts (prebuilt SDK)"
arch=('x86_64' 'aarch64')
url="https://github.com/mirkobrombin/foundation-lang"
license=('MIT OR Apache-2.0')
depends=(
  'gcc'
  'gcc-libs'
  'glibc'
  'zlib'
)
optdepends=(
  'clang: use Clang from a matching LLVM release for LTO builds'
  'lld: link-time optimization with Clang'
  'nodejs: JavaScript backend and Vite tooling'
  'npm: Vite tooling'
  'sdl3: SDL3 provider for foundation.ui.sdl'
  'openssl: OpenSSL provider for TLS and QUIC'
)
provides=("foundation=$pkgver")
conflicts=('foundation')
options=('!debug')

source_x86_64=("https://github.com/mirkobrombin/foundation-lang/releases/download/v${pkgver}/foundation-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/mirkobrombin/foundation-lang/releases/download/v${pkgver}/foundation-${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('6af18ed8cf385fdaa2ea67347ca6d442a85f34594f6c027cf8018c8bd3d1910f')
sha256sums_aarch64=('0d9e288f3a7655ecf37746dd1f5b3219afafdf0d565ef297f373fa66d4f430cd')

package() {
  local _sdk="${pkgdir}/usr/lib/foundation"
  local _archive_dir="${srcdir}/foundation-${pkgver}-linux-${CARCH}"

  # The SDK tools locate std/, foundation/, runtime/, libexec/ and share/
  # relative to the real executable path, so keep the archive layout intact.
  install -d "${_sdk}"
  cp -a "${_archive_dir}/." "${_sdk}/"

  install -d "${pkgdir}/usr/bin"
  local _bin
  for _bin in foundation foundationc foundationc-selfhost foundation-ls \
      foundation-mcp fnsh fnsh-sh-compact; do
    ln -s "../lib/foundation/bin/${_bin}" "${pkgdir}/usr/bin/${_bin}"
  done

  # Public C ABI headers
  install -d "${pkgdir}/usr/include/foundation"
  install -m644 "${_archive_dir}"/runtime/include/foundation/*.h \
    "${pkgdir}/usr/include/foundation/"
  install -m644 "${_archive_dir}/include/foundation/ui.h" \
    "${pkgdir}/usr/include/foundation/ui.h"

  install -Dm644 "${_archive_dir}/LICENSE-MIT" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${_archive_dir}/LICENSE-APACHE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
