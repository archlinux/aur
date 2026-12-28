pkgname=openergo
_upstream=0.4.0
pkgver=0.4.0
pkgrel=1
pkgdesc='Keyboard and mouse usage tracker and break reminders'
arch=('x86_64')
url='https://github.com/wpbrown/openergo'
license=('GPL-3.0-only')
depends=('alsa-lib' 'glibc' 'libgcc' 'systemd' 'systemd-libs')
makedepends=('cargo')
backup=('etc/openergo.toml')

# Rust's lld cannot link GCC LTO objects from bundled C dependencies.
options=('!lto')
source=("$url/releases/download/v0.4.0/$pkgname-$_upstream.tar.gz")
sha256sums=('9eec6d909aa7cbf3bec43aea5f97ce5ec309baa63dade65a7a4081d234b1e7e5')

build() {
    cd "$pkgname-$_upstream" || return

    # makepkg's RUSTFLAGS take precedence over .cargo/config.toml.
    export RUSTFLAGS="${RUSTFLAGS:-} --cfg tokio_unstable"
    # Let makepkg split out debug symbols before stripping the binaries.
    export CARGO_PROFILE_RELEASE_STRIP=none

    cargo build --release --locked -p openergo-server -p openergo-client -p openergo-cli
}

package() {
    cd "$pkgname-$_upstream" || return

    make stage DESTDIR="$pkgdir" PREFIX=/usr
    install -Dm644 docs/arch-install.md "$pkgdir/usr/share/doc/$pkgname/arch-install.md"
}
