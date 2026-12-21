# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Alexandros McCray <alexandros at amccray dot com>

pkgname=runa-bin
_name=runa
pkgver=0.16.3
pkgrel=1
pkgdesc="A fast and lightweight terminal file manager written in Rust"
arch=(x86_64 aarch64 ppc64le)
url="https://github.com/runa-fm/runa"
license=('Apache-2.0 OR MIT')
depends=(libgcc)
provides=(runa)
conflicts=(runa)
changelog=CHANGELOG.md
source_x86_64=("$pkgname-$pkgver-x86_64-gnu.tar.gz::$url/releases/download/v$pkgver/runa-linux-x86_64-gnu.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64-gnu.tar.gz::$url/releases/download/v$pkgver/runa-linux-aarch64-gnu.tar.gz")
source_ppc64le=("$pkgname-$pkgver-ppc64le-gnu.tar.gz::$url/releases/download/v$pkgver/runa-linux-ppc64le-gnu.tar.gz")
sha256sums_x86_64=('e6c2d15fc998ef45944f14d996a8feb134bd42b5fdcc1c054b16e9e2ba9c6349')
sha256sums_aarch64=('a6a4a4a2ec8ceb69be0c1c849da9ae89e7d5cb648a2a17379e37e85a5a615ea8')
sha256sums_ppc64le=('619a1e7fbb3c3a4e974904da59ab2a4ccbed18911c4ea7146fef1b028baf977f')

package() {
    cd "runa-linux-$CARCH-gnu"
    install -Dm755 rn -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE-{MIT,APACHE} -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md docs/configuration.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 docs/config-reference/{display,editor,general,keys,theme,commands}.md -t "$pkgdir/usr/share/doc/$pkgname/config-reference/"
}

