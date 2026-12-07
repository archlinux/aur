# Maintainer: Guru <anjanaya@gmail.com>
pkgname=weavon-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Drop-in Pandoc replacement in safe Rust, with built-in PDF engine, Lua filters and citeproc"
arch=('x86_64' 'aarch64')
url="https://weavon.org"
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('weavon')
conflicts=('weavon')
options=('!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/weavon/weavon/releases/download/v${pkgver}/weavon-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/weavon/weavon/releases/download/v${pkgver}/weavon-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ffe74a7d08e9ecf68b7690189ff8c11e1626b6caf279608a3a511109e9991712')
sha256sums_aarch64=('044bb58c7e7d47a7eb89519ab685d663a16179bf9249c5d687c67dffe672667f')

package() {
    cd "weavon-v${pkgver}-${CARCH}-unknown-linux-gnu"
    install -Dm755 weavon "${pkgdir}/usr/bin/weavon"

    ./weavon completions bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/weavon"
    ./weavon completions zsh  | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_weavon"
    ./weavon completions fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/weavon.fish"

    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE-MIT LICENSE-APACHE THIRD_PARTY_NOTICES.md
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/third_party" third_party/licences/*
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
