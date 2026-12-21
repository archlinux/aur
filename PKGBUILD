# Maintainer: Hunter <leij49456@gmail.com>

pkgname=occam-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Dependency-aware minimizer for multi-statement SQL'
arch=('x86_64')
url='https://github.com/lei-jia-xing/occam'
license=('MIT')
depends=('glibc' 'gmp')
optdepends=('duckdb: native DuckDB result oracle')
provides=('occam')
conflicts=('occam')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/occam-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('bb371ddb644edc5627a4489639c3b943a801435a2363a1933a4c13d3f35b6719')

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
