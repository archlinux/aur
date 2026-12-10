pkgname=wayloupe-git
pkgver=0.1.2.r0.g8b14530
pkgrel=1
pkgdesc='A Wayland screen magnifier with lens and fullscreen modes (git build)'
arch=('x86_64')
url='https://github.com/jmylchreest/wayloupe'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=("wayloupe=$pkgver")
conflicts=('wayloupe')
source=("git+$url.git" LICENSE)
sha256sums=('SKIP' 'da106d17d8b5f2bf746fc85325502fbb2f5d71698448dbfbeab28dfaa9c129eb')

pkgver() {
    cd "$srcdir/wayloupe"
    git describe --tags --long --match 'v[0-9]*' --abbrev=7 |
        sed -E 's/^v//; s/-([0-9]+)-(g[0-9a-f]+)$/.r\1.\2/'
}

prepare() {
    cd "$srcdir/wayloupe"
    cargo fetch --locked
}

build() {
    cd "$srcdir/wayloupe"
    cargo build --frozen --release --bin wayloupe --target-dir target
}

check() {
    cd "$srcdir/wayloupe"
    cargo test --frozen --release --target-dir target
}

package() {
    cd "$srcdir/wayloupe"
    install -Dm755 target/release/wayloupe "$pkgdir/usr/bin/wayloupe"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/wayloupe/README.md"
}
