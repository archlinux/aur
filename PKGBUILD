# Maintainer: Guru <anjanaya@gmail.com>
pkgname=weavon-bin
pkgver=0.3.3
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
sha256sums_x86_64=('01a6ea8d04415f6fe43eb0be061e0eb9e5640bfcd48a2b72b67d6ec1a7a7764a')
sha256sums_aarch64=('de0d226b56fcbcefd501b77a0b90f17198a1f4fc68900e06d9767afec420eaff')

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
