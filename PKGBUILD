# Maintainer: Stefanie Jane <stef@hyperbliss.tech>
pkgname=silkprint-bin
pkgver=0.1.1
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

sha256sums_x86_64=('0ee16e1da9e20b25e1aa5ca495838f53fdc35049917558ee8f712ee3be676d99')
sha256sums_aarch64=('d07478be0e39b7535c3a94b4d330bf610349f0b133bdc7e40263a190e18801c6')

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
