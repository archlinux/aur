pkgname=wayloupe-git
pkgver=0.1.3dev1
pkgrel=1
pkgdesc='Wayland screen magnifier with lens and fullscreen modes'
arch=('x86_64')
url='https://github.com/jmylchreest/wayloupe'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=("wayloupe=$pkgver")
conflicts=('wayloupe' 'wayloupe-bin')
_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "git+$url.git"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
    LICENSE
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
    'da106d17d8b5f2bf746fc85325502fbb2f5d71698448dbfbeab28dfaa9c129eb'
)

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/wayloupe"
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
