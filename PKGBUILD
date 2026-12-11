# Maintainer: sorou <contact@sorou.tech>
pkgname=himalaya-mcp
pkgver=2.2.2
pkgrel=1
pkgdesc="MCP server and Claude Code plugin for email access through the himalaya CLI"
arch=('any')
url="https://github.com/Data-Wise/himalaya-mcp"
license=('MIT')
depends=('nodejs>=22' 'himalaya')
makedepends=('npm')
optdepends=('xclip: clipboard tool for X11 desktops' 'wl-clipboard: Clipboard tools for Wayland desktops')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz" "UPSTREAM_LICENSE")
sha256sums=('f85d60cfb6b9a08350806625683105e0214fd1abe74bdcefdc64393762787703'
            '52ef7ca48ba411603f76a2cb203cff0be8b15810e72699d5d7fd5b9d1aa4744f')

build() {
  cd "$pkgname-$pkgver"
  npm ci --cache "$srcdir/npm-cache"
  npm run build:bundle
}

check() {
  cd "$pkgname-$pkgver"
  npm test
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 dist/cli/index.js "$pkgdir/usr/lib/$pkgname/dist/cli/index.js"
  install -Dm644 dist/index.js "$pkgdir/usr/lib/$pkgname/dist/index.js"
  install -Dm644 package.json -t "$pkgdir/usr/lib/$pkgname/"
  install -Dm644 .claude-plugin/marketplace.json -t "$pkgdir/usr/lib/$pkgname/.claude-plugin/"
  cp -r himalaya-mcp-plugin "$pkgdir/usr/lib/$pkgname/"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/dist/cli/index.js" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 man/man1/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/UPSTREAM_LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
