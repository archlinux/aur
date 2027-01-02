# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Alexandros McCray <alexandros at amccray dot com>

pkgname=runa-bin
_name=runa
pkgver=0.17.0
pkgrel=2
pkgdesc="A fast and lightweight terminal file manager written in Rust"
arch=(x86_64 aarch64 powerpc64le)
url="https://github.com/runa-fm/runa"
license=('Apache-2.0 OR MIT')
depends=(libgcc)
provides=(runa)
conflicts=(runa)
changelog=CHANGELOG.md
source_x86_64=("$url/releases/download/v$pkgver/runa-$pkgver-linux-x86_64-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/runa-$pkgver-linux-aarch64-gnu.tar.gz")
source_powerpc64le=("$url/releases/download/v$pkgver/runa-$pkgver-linux-ppc64le-gnu.tar.gz")
sha256sums_x86_64=('884289af291ec0c8940e76d41836ec1b5798095f8ff39e2b6cb2745a66f54c67')
sha256sums_aarch64=('5e81ef35003bf915c6a238ccda07df5b1ba0d938af0151668e4fb19b92374df1')
sha256sums_powerpc64le=('01c9e1364e2c03c14479ff208041d1fb3dc52af172b61fd5e2f9fbdfd1012fa9')

package() {
    cd "runa-$pkgver-linux-${CARCH/powerpc64le/ppc64le}-gnu"
    install -Dm755 rn -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE-{MIT,APACHE} -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md docs/configuration.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 docs/config-reference/{display,editor,general,keys,theme,commands}.md -t "$pkgdir/usr/share/doc/$pkgname/config-reference/"
}

