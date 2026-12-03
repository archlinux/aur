# Maintainer: Martin Scherer <m.scherer@fu-berlin.de>

pkgname=thunderbird-mcp
pkgver=0.11.0
pkgrel=1
pkgdesc='MCP server for Thunderbird - lets AI assistants access email, contacts and calendars'
arch=('any')
url='https://github.com/TKasperczyk/thunderbird-mcp'
license=('MIT')
depends=('thunderbird>=128' 'nodejs')
# The extension is the prebuilt release XPI; the stdio bridge (mcp-bridge.cjs)
# is not a release asset, so it comes from the tag's source tarball.
source=("$pkgname-$pkgver.xpi::$url/releases/download/v$pkgver/thunderbird-mcp-v$pkgver.xpi"
        "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
noextract=("$pkgname-$pkgver.xpi")
sha256sums=('5a0d3798bd811096dbba959beaae18f738d916c5a4a5c73e36fa754c9a13629a'
            'f2a244a3ea7eec46676582463b59e422ecb135d4a8a977165cbed614170d8555')

_extid='thunderbird-mcp@tkasperczyk.dev'

package() {
  # Thunderbird extension, installed system-wide
  install -Dm644 "$pkgname-$pkgver.xpi" \
    "$pkgdir/usr/lib/thunderbird/extensions/$_extid.xpi"

  # stdio <-> HTTP bridge (plain Node, no npm dependencies).
  # package.json sits next to it because the bridge reads its version from there.
  cd "$pkgname-$pkgver"
  install -Dm755 mcp-bridge.cjs "$pkgdir/usr/lib/$pkgname/mcp-bridge.cjs"
  install -Dm644 package.json "$pkgdir/usr/lib/$pkgname/package.json"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/mcp-bridge.cjs" "$pkgdir/usr/bin/$pkgname"

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
