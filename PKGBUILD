# Maintainer: Project maintainers
pkgname=recursh-git
pkgver=0.0.6
pkgrel=2
pkgdesc='Encrypted shell history with interactive search and optional sharing across devices'
arch=(x86_64 aarch64)
url=https://github.com/jmylchreest/recursh
license=(MIT)
depends=(glibc libgcc)
optdepends=('zsh: interactive history integration' 'keyutils: passphrase session cache' 'org.freedesktop.secrets: automatic key storage')
makedepends=(cargo git)
provides=("recursh=$pkgver")
conflicts=(recursh recursh-bin)
_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "recursh::git+$url.git#branch=main"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
)

# Cargo compiles C dependencies such as ring through the cc crate, which honours
# CFLAGS. makepkg adds its LTO flags to CFLAGS for the build functions only, and
# GCC then emits LTO-only objects that a linker without the GCC LTO plugin, such
# as rust-lld, cannot link. Keep machine code in the objects so the build links
# with any linker. Call this from build() and check(), where the flags are set.
_lto_objects() {
    case "${CFLAGS-}" in
        *-flto*) export CFLAGS="$CFLAGS -ffat-lto-objects" ;;
    esac
}

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/recursh"
}

prepare() {
    cd "$srcdir/recursh"
    CARGO_NET_GIT_FETCH_WITH_CLI=true cargo fetch --locked
}

build() {
    cd "$srcdir/recursh"
    _lto_objects
    cargo build --frozen --release --bin recursh
}

check() {
    cd "$srcdir/recursh"
    _lto_objects
    cargo test --frozen --release --workspace
}

package() {
    cd "$srcdir/recursh"
    install -Dm755 target/release/recursh "$pkgdir/usr/bin/recursh"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/recursh/README.md"
}
