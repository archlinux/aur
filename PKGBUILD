# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-mcp binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-mcp-bin
_app=soroi-mcp
pkgver=0.2.1
pkgrel=1
pkgdesc="MCP server for the Soroi Desktop apps: Claude finds files, checks disk space, updates apps, adds Dispatch tasks and looks through videos (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('ffmpeg: frames and subtitles of videos')
provides=('soroi-mcp')
conflicts=('soroi-mcp')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b91ea2689f3aa74fbd1f3197ad2bb2d2f28567177e0b730f982c4659823da528')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-mcp "$pkgdir/usr/bin/soroi-mcp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
