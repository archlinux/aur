# If you have a problem/question or want to improve this PKGBUILD,
# you can create an issue/pull request on this Github repository:
#
# https://github.com/siaeyy/PKGBUILDs
#
# You can still use the Arch website as well.
#

pkgname=instagram-cli
pkgver=2.2.0
pkgrel=1
pkgdesc="Instagram's terminal UI app - The ultimate weapon against brainrot"
arch=('any')
url="https://github.com/supreme-gg-gg/instagram-cli"
license=('MIT')
depends=('nodejs>=22')
makedepends=('nodejs>=22')
source=("https://registry.npmjs.org/@i7m/instagram-cli/-/instagram-cli-$pkgver.tgz")
sha256sums=('124dff53e4014d5757b45dfaa3a5dd74fa509c0a259352608507bb2c7d54a554')

prepare() {
    cd "$srcdir/package"
    env npm install
}

package() {
    install -d "$pkgdir/usr/lib/$pkgname"
    mv "$srcdir/package/"* "$pkgdir/usr/lib/$pkgname/"

    cd "$pkgdir/usr/lib/$pkgname"
    mkdir -p "$pkgdir/usr/bin"

    bin="/usr/lib/$pkgname/dist/cli.js"

    ln -s "$bin" "$pkgdir/usr/bin/$pkgname"

    chmod +x "$pkgdir/$bin"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
