# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>

pkgname=nestbolt
pkgver=0.4.0
pkgrel=1
pkgdesc='2D nesting for fixed sheets (laser, CNC, plasma), built on sparrow and jagua-rs: CLI and MCP server'
arch=('x86_64' 'aarch64')
url='https://github.com/skulitom/Nestbolt'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
# The release's source archive (0.6 MB) rather than the tag archive, which includes the 5.5 GB of
# benchmark data.
source=("${url}/releases/download/v${pkgver}/${pkgname}-v${pkgver}-source.tar.gz")
sha256sums=('3182f9a6aaf0e547d3943162525db76303602022c5f2d299c230def4b92793b6')
_srcdir="${pkgname}-v${pkgver}-source"

prepare() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p nestbolt-cli -p nestbolt-mcp
}

check() {
    cd "${_srcdir}"
    # Nest the repository's example parts and let nestbolt's own validator check the layout:
    # a failed or invalid nest exits non-zero.
    local out="${srcdir}/check"
    rm -rf "${out}"
    target/release/nestbolt import examples/parts.svg --output "${srcdir}/check-lib.json"
    target/release/nestbolt nest --library "${srcdir}/check-lib.json" --request examples/nest-request.json \
        --out-dir "${out}" --seconds 2 --repeatable --seed 1 2>/dev/null
}

package() {
    cd "${_srcdir}"
    install -Dm755 target/release/nestbolt target/release/nestbolt-mcp -t "${pkgdir}/usr/bin"
    install -Dm644 LICENSE THIRD_PARTY_NOTICES -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 README.md llms.txt -t "${pkgdir}/usr/share/doc/${pkgname}"
    local bin="target/release/nestbolt"
    install -d "${pkgdir}/usr/share/bash-completion/completions" "${pkgdir}/usr/share/zsh/site-functions" \
        "${pkgdir}/usr/share/fish/vendor_completions.d"
    "${bin}" completions bash > "${pkgdir}/usr/share/bash-completion/completions/nestbolt"
    "${bin}" completions zsh > "${pkgdir}/usr/share/zsh/site-functions/_nestbolt"
    "${bin}" completions fish > "${pkgdir}/usr/share/fish/vendor_completions.d/nestbolt.fish"
}
