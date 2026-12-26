# Maintainer: Randal <three-dim-sky@foxmail.com>
# https://github.com/TD-Sky/PKGBUILDs

pkgname=dagtoc
pkgver=6.0.0
pkgrel=1
pkgdesc="A CLI tool for operating pdf contents"
arch=('any')
url="https://github.com/TD-Sky/dagtoc"
license=('MIT')
provides=("${pkgname}")
conflicts=("${pkgname}-bin")
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/v${pkgver}.tar.gz")
sha256sums=('3116ce2fb5e14a2ee8f5a6a1b6b6a67684c722b2b4fb0b3b6c0c2f3a3245be56')

prepare() {
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen

    mkdir -p completions
    ./target/release/dagtoc completion --shell zsh >completions/_dagtoc
    ./target/release/dagtoc completion --shell bash >completions/dagtoc.bash
    ./target/release/dagtoc completion --shell fish >completions/dagtoc.fish
    ./target/release/dagtoc completion --shell nu >completions/dagtoc.nu
}

package() {
    cd "${pkgname}-${pkgver}"

    install -Dm 755 target/release/dagtoc -t "${pkgdir}/usr/bin"

    install -Dm 644 completions/_dagtoc -t "${pkgdir}/usr/share/zsh/site-functions"
    install -Dm 644 completions/dagtoc.bash "${pkgdir}/usr/share/bash-completion/completions/dagtoc"
    install -Dm 644 completions/dagtoc.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d"
    install -Dm 644 completions/dagtoc.nu -t "${pkgdir}/usr/share/nushell/vendor/autoload"

    install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
