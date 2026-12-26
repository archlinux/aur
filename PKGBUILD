# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-mcp binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-mcp-bin
_app=soroi-mcp
pkgver=0.3.0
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
sha256sums_x86_64=('f2d008c9bf49d8587c65e0f765a2ce6472ab61470f587867b371caa61b04d976')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-mcp "$pkgdir/usr/bin/soroi-mcp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
