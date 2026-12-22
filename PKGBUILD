# Maintainer: Guru <anjanaya@gmail.com>
pkgname=weavon-bin
pkgver=0.3.2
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
sha256sums_x86_64=('848363283791c439af92ecd895d13e401e6d53badca9bec8fd862354977c728b')
sha256sums_aarch64=('6d798cc2793da64becfea83db407d26dc96d3be8cc183cbe0f687f245d85a8da')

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
