# Maintainer: Chris Werner Rau <aur@cwrau.io>

pkgname=capi-shell-mcp
pkgver=3.1.0 # renovate: datasource=github-releases depName=cwrau/capi-shell-mcp
pkgrel=2
pkgdesc="MCP provider for capi-shell — exec into cluster-api workload clusters"
url="https://github.com/cwrau/$pkgname"
arch=('x86_64' 'aarch64')
license=('MIT')
install="$pkgname.install"
provides=('capo-shell-mcp')
conflicts=('capo-shell-mcp')
replaces=('capo-shell-mcp')
# CI cross-builds a static Go binary per-arch and bundles it with LICENSE
# and the systemd units into a per-arch release asset -- no separate
# source archive needed.
source_x86_64=("$pkgname-$pkgver-linux-amd64.tar.gz::$url/releases/download/v$pkgver/$pkgname-linux-amd64.tar.gz")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.gz::$url/releases/download/v$pkgver/$pkgname-linux-arm64.tar.gz")
sha256sums_x86_64=('f977b9c7bf4d219137ef0a6bb6ec5225f0d25051c3dc641a3ddb9f17e2228837')
sha256sums_aarch64=('81c50191d5739e7ee149b572ea34975d0702ebb2c09335b067bca312ae33aad6')

package() {
  install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -dm755 "$pkgdir/usr/lib/systemd/user"
  install -m644 "$srcdir/$pkgname.service" "$srcdir/$pkgname-config.path" \
    "$srcdir/$pkgname-config.service" "$pkgdir/usr/lib/systemd/user/"
}
