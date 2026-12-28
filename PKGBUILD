pkgname=openergo-git
pkgver=0.4.1.r0.g4a24b81   # Updated by pkgver() on every build. Do not edit.
pkgrel=1
pkgdesc='Keyboard and mouse usage tracker and break reminders'
arch=('x86_64')
url='https://github.com/wpbrown/openergo'
license=('GPL-3.0-only')
depends=('alsa-lib' 'glibc' 'libgcc' 'systemd' 'systemd-libs')
makedepends=('cargo' 'git')
provides=('openergo')
conflicts=('openergo')
backup=('etc/openergo.toml')

# Rust's lld cannot link GCC LTO objects from bundled C dependencies.
options=('!lto')
source=("git+$url.git")
sha256sums=('SKIP')

# The last stable release, then the commits since it. RC tags are excluded because an
# RC and its stable release can be on the same commit.
pkgver() {
    cd openergo || return
    git describe --long --tags --match 'v[0-9]*' --exclude '*-rc*' |
        sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

build() {
    cd openergo || return

    # makepkg's RUSTFLAGS take precedence over .cargo/config.toml.
    export RUSTFLAGS="${RUSTFLAGS:-} --cfg tokio_unstable"
    # Let makepkg split out debug symbols before stripping the binaries.
    export CARGO_PROFILE_RELEASE_STRIP=none

    cargo build --release --locked -p openergo-server -p openergo-client -p openergo-cli
}

package() {
    cd openergo || return

    make stage DESTDIR="$pkgdir" PREFIX=/usr
    install -Dm644 docs/arch-install.md "$pkgdir/usr/share/doc/openergo/arch-install.md"
}
