# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>
#
# Separate from aurcache-worker: the server needs no devtools, base-devel or
# sudo, and most build machines do not want a server. Both are installable
# together and share the `aurcache` user.

pkgname=aurcache-server
pkgver=0.7.0
pkgrel=1
pkgdesc="Build server and pacman repository for Arch Linux packages from the AUR"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/Lukas-Heiligenbrunner/AURCache"
license=(MIT)
# alpm-pkgbuild-bridge is what parses a PKGBUILD; without it every package add
# fails. The server runs it through aurcache-sandbox, both by absolute path,
# and the two speak an interface (`aurcache-sandbox parse ...`) that only
# grows within a major version. The sandbox is released on its own, so this
# is a lower bound: raise it when the server needs a newer sandbox.
# libgit2 and xz are what the binary actually links (`ldd` on the built
# artifact, not guesswork): libgit2-sys uses the system library when it finds
# one, which on Arch it does. openssl is deliberately absent -- the TLS stack
# here is rustls over aws-lc-rs/ring, and nothing links libssl.
depends=(gcc-libs libgit2 xz alpm-pkgbuild-bridge 'aurcache-sandbox>=0.6.0')
# rust-wasm supplies the wasm32-unknown-unknown std the frontend compiles
# against. The JS glue needs no wasm-bindgen command: the build generates it
# with the wasm-bindgen library, pinned in Cargo.lock beside the crate.
makedepends=(cargo git libgit2 rust-wasm)
backup=(etc/aurcache/server.env)
# !lto because makepkg's LTO puts `-flto=auto` into CFLAGS, which the `cc` crate
# passes to the C in `aws-lc-sys` and `ring`. That yields GCC LTO bytecode in
# their static archives, and rustc links with `ld.lld`, which cannot read it --
# the build then fails at link with undefined `aws_lc_*` symbols and no error
# from the build script. Rust's own LTO is cargo's business regardless.
# !strip because stripping is done by cargo (see common.sh); makepkg would use
# the host's binutils, which cannot strip a foreign binary.
# !debug because debug packaging works by splitting out what `strip` removes;
# with !strip it produces nothing but an empty /usr/src/debug the package would
# then own for no reason.
options=(!strip !lto !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgname-v$pkgver.tar.gz")
sha256sums=('97f5ddf4ec72372abd74e5aa32795ff641af8cc7cc0c8b6544a9b9c5b688a3b7')

_srcdir="AURCache-$pkgname-v$pkgver"

prepare() {
    cd "$_srcdir/backend"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir/backend"
    # `static` embeds the web UI in the binary, which is what makes the native
    # install one unit with nothing to serve separately.
    _aurcache_cargo_build --features aurcache-api/static -p aurcache
}

package() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir"
    packaging/install-files.sh server "$pkgdir" "$PWD" "backend/$(_aurcache_release_dir)"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
