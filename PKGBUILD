# Maintainer: agony <27015 at riseup dot net>

pkgname=merman-bin
_pkgname=merman
pkgver=0.13.0
pkgrel=1
pkgdesc='Mermaid.js, but headless, in Rust (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/Latias94/merman'
license=('MIT OR Apache-2.0')
depends=('fontconfig' 'glibc' 'libgcc')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("merman-cli-${pkgver}-x86_64.tar.xz::${_release}/merman-cli-x86_64-unknown-linux-gnu.tar.xz"
               "merman-lsp-${pkgver}-x86_64.tar.xz::${_release}/merman-lsp-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("merman-cli-${pkgver}-aarch64.tar.xz::${_release}/merman-cli-aarch64-unknown-linux-gnu.tar.xz"
                "merman-lsp-${pkgver}-aarch64.tar.xz::${_release}/merman-lsp-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('8d695d23cb21a6c4f5ea1112784660399e41a7658c0f902594a4427f05c991e2'
                   '54a2d712b045611687639f0be9ce311647a8299268b8c9021cdd61467f850eba')
sha256sums_aarch64=('44a0eea0c4b4249a130906a79b6cf1cf94e5c9cf8f6587f1fbb939fe896ab8d9'
                    '02a1aafbd44df4bdc54f63775c07a6fe0f26205142501d2577e96e4a0e5c79c0')

package() {
  local cli="merman-cli-${CARCH}-unknown-linux-gnu"
  local lsp="merman-lsp-${CARCH}-unknown-linux-gnu"
  install -Dm755 "${cli}/merman-cli" "${lsp}/merman-lsp" -t "${pkgdir}/usr/bin"
  install -Dm644 "${cli}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${cli}/completions/merman-cli.bash" "${pkgdir}/usr/share/bash-completion/completions/merman-cli"
  install -Dm644 "${cli}/completions/merman-cli.fish" -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 "${cli}/completions/_merman-cli" -t "${pkgdir}/usr/share/zsh/site-functions"
  install -Dm644 "${cli}"/man/*.1 -t "${pkgdir}/usr/share/man/man1"
}
