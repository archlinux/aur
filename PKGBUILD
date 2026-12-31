# Maintainer: David Borzek <mail@davidborzek.de>
pkgname=ringo-mcp-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="MCP server over stdio exposing ringo SIP agents for LLM-driven telephony"
arch=('x86_64' 'aarch64')
url="https://github.com/davidborzek/ringo"
license=('MIT')
# baresip/libre/OpenSSL are statically linked into the binary; opus and spandsp
# are linked dynamically (same as the Homebrew formula).
depends=('opus' 'spandsp')
provides=('ringo-mcp')
conflicts=('ringo-mcp')
source_x86_64=("ringo-mcp-$pkgver-x86_64.tar.gz::https://github.com/davidborzek/ringo/releases/download/ringo-mcp-v0.2.0/ringo-mcp-0.2.0-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("ringo-mcp-$pkgver-aarch64.tar.gz::https://github.com/davidborzek/ringo/releases/download/ringo-mcp-v0.2.0/ringo-mcp-0.2.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b80dc1432635f2626b15a5dd8bb68d4ee0ce280481ddd00ded48c127835c1750')
sha256sums_aarch64=('0570183f01d654891fabfd7443e7cd6e743eaab68048d09db2285393ecde9303')

package() {
  case "$CARCH" in
    x86_64) _target="x86_64-unknown-linux-gnu" ;;
    aarch64) _target="aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "$srcdir/ringo-mcp-$pkgver-$_target/ringo-mcp" "$pkgdir/usr/bin/ringo-mcp"
}
