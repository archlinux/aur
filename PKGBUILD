# Maintainer: @aardbol
pkgname=pi-agent-rust-bin
_pkgname=pi
_minisign_key='RWTQGPeLsnm9G7VFdFWkkcRi3wJK/PqsYxWC+oLNN74W9IjBxRU1Xu70'
pkgver=0.9.0
pkgrel=1
pkgdesc='High-performance AI coding agent CLI - Rust port of Pi Agent'
arch=('x86_64' 'aarch64')
url='https://github.com/Dicklesworthstone/pi_agent_rust'
license=('LicenseRef-MIT-wit-LLM-rider')
depends=('glibc')
makedepends=('minisign')
optdepends=(
    'tmux: background bash capabilities'
    'fd: system-provided backend find tool'
    'ripgrep: system-provided backend grep tool'
)
provides=('pi-agent-rust' 'pi')
conflicts=('pi-agent-rust' 'pi-agent-rust-git' 'pi')
options=('!strip' '!debug')

source_x86_64=(
    "${_pkgname}-${pkgver}-linux-amd64.tar.xz::${url}/releases/download/v${pkgver}/pi-linux-amd64.tar.xz"
    "${_pkgname}-${pkgver}-linux-amd64.tar.xz.minisig::${url}/releases/download/v${pkgver}/pi-linux-amd64.tar.xz.minisig"
)
source_aarch64=(
    "${_pkgname}-${pkgver}-linux-arm64.tar.xz::${url}/releases/download/v${pkgver}/pi-linux-arm64.tar.xz"
    "${_pkgname}-${pkgver}-linux-arm64.tar.xz.minisig::${url}/releases/download/v${pkgver}/pi-linux-arm64.tar.xz.minisig"
)
# Verified via Minisign in prepare() instead
sha256sums_x86_64=('SKIP' 'SKIP')
sha256sums_aarch64=('SKIP' 'SKIP')

prepare() {
    local pi_arch
    case "$CARCH" in
        x86_64)  pi_arch=amd64 ;;
        aarch64) pi_arch=arm64 ;;
    esac

    minisign -V -H -Q \
        -m "$srcdir/${_pkgname}-${pkgver}-linux-${pi_arch}.tar.xz" \
        -x "$srcdir/${_pkgname}-${pkgver}-linux-${pi_arch}.tar.xz.minisig" \
        -P "$_minisign_key"
}

package() {
    install -Dm755 "$srcdir/${_pkgname}" "$pkgdir/usr/bin/${_pkgname}"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

    "$pkgdir/usr/bin/${_pkgname}" completions bash > "$srcdir/${_pkgname}.bash"
    "$pkgdir/usr/bin/${_pkgname}" completions zsh > "$srcdir/_${_pkgname}"
    "$pkgdir/usr/bin/${_pkgname}" completions fish > "$srcdir/${_pkgname}.fish"
    install -Dm644 "$srcdir/${_pkgname}.bash" "$pkgdir/usr/share/bash-completion/completions/${_pkgname}"
    install -Dm644 "$srcdir/_${_pkgname}" "$pkgdir/usr/share/zsh/site-functions/_${_pkgname}"
    install -Dm644 "$srcdir/${_pkgname}.fish" "$pkgdir/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
}
