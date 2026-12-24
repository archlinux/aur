# Maintainer: Stefanie Jane <stef@hyperbliss.tech>
pkgname=silkprint-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Read Markdown, PDFs, books, and more in your terminal, or typeset them as PDFs"
arch=('x86_64' 'aarch64')
url="https://github.com/hyperb1iss/silkprint"
license=('Apache-2.0' 'OFL-1.1')
depends=('glibc>=2.28')
provides=('silkprint')
conflicts=('silkprint')
options=('!debug')

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/silkprint-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/silkprint-linux-arm64.tar.gz")

sha256sums_x86_64=('0b488cae694370f0b23ed4faf8ea87f4415255c3b0a09f6344c8b83dfca29f5d')
sha256sums_aarch64=('f06092f2fe1a5474a31593ec7ace6dc64367ae53508280e7e1e0ca05322a67f6')

package() {
    cd silkprint-linux-*/
    install -Dm755 -t "${pkgdir}/usr/bin" silkprint sp
    install -Dm644 -t "${pkgdir}/usr/share/man/man1" man/silkprint.1 man/sp.1
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" licenses/*
    install -Dm644 -t "${pkgdir}/usr/share/doc/silkprint" README.md

    install -Dm644 completions/_silkprint -t "${pkgdir}/usr/share/zsh/site-functions"
    local name
    for name in silkprint sp; do
        install -Dm644 completions/silkprint.bash "${pkgdir}/usr/share/bash-completion/completions/${name}"
        install -Dm644 completions/silkprint.fish "${pkgdir}/usr/share/fish/vendor_completions.d/${name}.fish"
    done
}
