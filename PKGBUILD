# Maintainer: Stefanie Jane <stef@hyperbliss.tech>
pkgname=silkprint-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Read Markdown, PDFs, books, and more in your terminal, or typeset them as PDFs"
arch=('x86_64' 'aarch64')
url="https://github.com/hyperb1iss/silkprint"
license=('Apache-2.0' 'OFL-1.1')
depends=('glibc>=2.28')
provides=('silkprint')
conflicts=('silkprint')

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/silkprint-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/silkprint-linux-arm64.tar.gz")

sha256sums_x86_64=('2c7730bdb69c773499376396c3db82708274d43fd74ac887431edae942989b5e')
sha256sums_aarch64=('3d0566a4af4c23efa80fe6c1ff58e867c69cf4b64c7f0beb310df3dedcd6b6d5')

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
