# Maintainer: Agil Mammadov <mammadovagil@proton.me>

pkgname=foundation-bin
pkgver=1.7.11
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
sha256sums_x86_64=('15a999e8b3a93fa42e597ca3309c0fc6430ac25569dfabf1a16bf79747e029ac')
sha256sums_aarch64=('f0fcb263ac2c6ffbb049c42e4428a60342931014455215270e4932e33bf42b38')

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
