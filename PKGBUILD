# Maintainer: Svätopluk Hanzel <svatoplukhanzel@pm.me>
pkgname=kraken-cli-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Kraken exchange CLI, interactive shell, and MCP server (upstream binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/krakenfx/kraken-cli'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("kraken-cli=$pkgver")
conflicts=('kraken-cli')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/kraken-cli-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('c1a15f912e92f0a3cbe43684547a6db8fb64e0be8fa26178ce49746a1d64aafb')
source_aarch64=("$url/releases/download/v$pkgver/kraken-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('db237ef561d6e662b7e979b299955b7fe80bf521c4a185bfc895574579c9aa21')

package() {
  cd "kraken-cli-$CARCH-unknown-linux-gnu"
  install -Dm755 kraken{,-mcp,-shell} -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md CHANGELOG.md DISCLAIMER.md SECURITY.md -t "$pkgdir/usr/share/doc/$pkgname"
}
