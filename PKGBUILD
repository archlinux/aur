# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=codewhale
pkgver=0.10.5
pkgrel=1
pkgdesc="CodeWhale (formerly DeepSeek-TUI) - DeepSeek-first agentic terminal for open-source coding models"
arch=('x86_64' 'aarch64')
# Upstream moved from Hmbown/CodeWhale to the codewhale-hq organization.
url="https://github.com/codewhale-hq/Codewhale"
license=('MIT')
depends=('glibc' 'gcc-libs' 'dbus')
makedepends=('rust' 'cargo')
# The experimental extension host ([features] extension_host) runs the embedded
# TypeScript bundle in Node; Bun is only qualified on macOS.
# Shell commands and extension host code are sandboxed with bubblewrap when
# /usr/bin/bwrap is installed and works; without it they run unsandboxed.
optdepends=('nodejs: run plugins through the experimental extension host'
            'bubblewrap: sandbox shell commands and extension host code')
provides=('codewhale-tui' 'deepseek' 'deepseek-tui')
conflicts=('codewhale-bin' 'codewhale-tui' 'deepseek' 'deepseek-tui' 'deepseek-tui-bin')
# Upstream's release binaries have no debug symbols.
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0054bc1e0cd0380e1d84a2176010e81dc8442a789601efe9bda20303c23b6d83')
_commit=fbfb04730783a5ba2242b3307939c3cda58a951e

prepare() {
    cd "Codewhale-${pkgver}"

    # Keep cargo state inside $srcdir so the build is reproducible and
    # never touches ~/.cargo.
    export CARGO_HOME="${srcdir}/.cargo"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "Codewhale-${pkgver}"

    export CARGO_HOME="${srcdir}/.cargo"
    # aws-lc-sys links a system AWS-LC (Arch: libcrypto-awslc) when pkg-config
    # finds one, adding an undeclared dependency. Always build the bundled copy.
    export AWS_LC_SYS_USE_SYSTEM=0
    export RUSTUP_TOOLCHAIN=stable
    export CODEWHALE_BUILD_SHA="${_commit}"
    # Do not retain the build workspace or Cargo cache in Rust panic paths or
    # rquickjs-sys's compiled C source-location strings.
    # rustc rewrites std's /rustc/<commit> paths to the local rust-src copy when
    # that component is installed (e.g. ~/.rustup/...); map it back.
    local _sysroot _rustc_commit
    _sysroot="$(rustc --print sysroot)"
    _rustc_commit="$(rustc -vV | sed -n 's/^commit-hash: //p')"
    export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}/Codewhale-${pkgver}=/build/codewhale --remap-path-prefix=${srcdir}/.cargo/registry=/cargo-registry --remap-path-prefix=${_sysroot}/lib/rustlib/src/rust=/rustc/${_rustc_commit}"
    export CFLAGS="${CFLAGS} -ffile-prefix-map=${srcdir}=/build -fdebug-prefix-map=${srcdir}=/build"


    # crates/cli ships codewhale. v0.10.1 removed the separate codewhale-tui
    # [[bin]] from crates/tui (it is now a library only); upstream publishes
    # codewhale-tui as a byte-identical copy of codewhale, so package() links it.
    cargo build --frozen --release -p codewhale-cli --bin codewhale
}

package() {
    cd "Codewhale-${pkgver}"

    install -Dm755 "target/release/codewhale"     "${pkgdir}/usr/bin/codewhale"
    ln -s codewhale "${pkgdir}/usr/bin/codewhale-tui"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
