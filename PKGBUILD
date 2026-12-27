# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.21
pkgrel=1
pkgdesc="Connects your own AI assistant to werkright, a CLI and MCP server for job search and applications"
arch=('x86_64' 'aarch64')
url="https://github.com/werkright/werkright-agent"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs')
optdepends=('chromium: runs the application forms, Chrome, Edge and Brave work too')
provides=('werkright')
conflicts=('werkright')
options=('!debug')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/werkright-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/werkright-linux-arm64.tar.gz")
sha256sums_x86_64=('97df030fa040341f13129bf619e8ba756f856981bbfd59459ae8822a6905c79b')
sha256sums_aarch64=('226f0ae596c2d3d03fd964febae2e2bf37cf839d443995986c43ddb4f5f48424')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
