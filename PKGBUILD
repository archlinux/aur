# Maintainer: Hunter <leij49456@gmail.com>

pkgname=occam-bin
pkgver=0.5.3
pkgrel=1
pkgdesc='Dependency-aware minimizer for multi-statement SQL'
arch=('x86_64')
url='https://github.com/lei-jia-xing/occam'
license=('MIT')
depends=('glibc' 'gmp')
optdepends=('duckdb: native DuckDB result oracle' 'sqlite: native SQLite result oracle')
provides=('occam')
conflicts=('occam')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/occam-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('ad252df7e0146637a0bc6f7d9c876f4c08bc621a8b0c0837b4233958fc8ac47d')

build() {
  local shell
  for shell in bash zsh fish; do
    "${srcdir}/occam" "--completion=${shell}" > "${srcdir}/occam.${shell}"
  done
}

package() {
  install -Dm755 "${srcdir}/occam" "${pkgdir}/usr/bin/occam"
  install -Dm644 "${srcdir}/occam.bash" "${pkgdir}/usr/share/bash-completion/completions/occam"
  install -Dm644 "${srcdir}/occam.zsh" "${pkgdir}/usr/share/zsh/site-functions/_occam"
  install -Dm644 "${srcdir}/occam.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/occam.fish"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
