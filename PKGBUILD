# Maintainer: Cassidy Marble <cassidy at marble dot sh>
# shellcheck disable=SC2034,SC2154
pkgname=lattice-ircd
pkgver=0.1.3
pkgrel=1
pkgdesc="Post-quantum IRC server with mandatory ML-DSA mutual TLS"
url="https://github.com/Mosaic-Software-SpA/lattice-ircd"
arch=('x86_64' 'aarch64')
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'openssl')
makedepends=('cargo' 'rust' 'cmake' 'clang' 'perl')
install="$pkgname.install"
# aws-lc-sys compiles C objects; GCC LTO objects from a user's makepkg.conf
# are not resolvable by rust-lld, so keep LTO off for this package.
options=('!lto')
# The release tarball is generated deterministically by
# scripts/make-release-tarball.sh and attached to the GitHub release.
source=("$pkgname-$pkgver.tar.gz::https://github.com/Mosaic-Software-SpA/lattice-ircd/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz"
        "$pkgname.service"
        "$pkgname.sysusers")
sha256sums=('20493860c6d80d5d99552d2fbbb3aaaf265addfbcdbdc1745f7d782934376222'
            'e6f0f9a0e59191dcfa96b1aa9c6865fe93a2842d698021a72aedcc41d3b239a5'
            'fc24b933e5d26343405362c677bc82cb24ee5568a8b92727a06a68092429f95c')

build() {
    cd "$srcdir/$pkgname-$pkgver" || return 1
    cargo build --release --locked --all-features
}

check() {
    cd "$srcdir/$pkgname-$pkgver" || return 1
    # Keep the integration tests from racing for ephemeral ports in a chroot.
    RUST_TEST_THREADS=1 cargo test --release --locked --all-features
}

package() {
    cd "$srcdir/$pkgname-$pkgver" || return 1

    install -Dm755 target/release/ircd "$pkgdir/usr/bin/lattice-ircd"
    install -Dm755 target/release/ircd-cert "$pkgdir/usr/bin/lattice-ircd-cert"

    install -Dm644 ircd.example.toml "$pkgdir/etc/lattice-ircd/ircd.toml.example"
    install -Dm644 motd.example.txt "$pkgdir/etc/lattice-ircd/motd.example.txt"

    install -Dm644 "$srcdir/$pkgname.service" \
        "$pkgdir/usr/lib/systemd/system/$pkgname.service"
    install -Dm644 "$srcdir/$pkgname.sysusers" \
        "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"

    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 SECURITY.md "$pkgdir/usr/share/doc/$pkgname/SECURITY.md"
    install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
