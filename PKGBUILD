# Maintainer: Guru <anjanaya@gmail.com>
pkgname=weavon-bin
pkgver=0.3.1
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
sha256sums_x86_64=('737de0503131d3741b324823d593f6bfe07a8b92a99a1b6a376ef54831aaba6e')
sha256sums_aarch64=('7104322b87b79f492a3fc16bef8c2ebb1e57dfe3acc389c13b244eb2d8d872c6')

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
