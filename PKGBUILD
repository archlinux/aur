# Maintainer: kvm404
#
# abu from the release's prebuilt binary (the AUR package "abu-bin"). The source of truth is packaging/arch/ in
# https://github.com/kvm404/auren-browser-use; the release workflow sets pkgver and the checksum and pushes it to
# the AUR. The extension is inside the binary: `abu setup <browser>` unpacks it.

pkgname=abu-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Lets AI agents work in your real browser: the host, command line and MCP server for the Auren Browser Use extension'
arch=('x86_64')
options=('!debug')   # a prebuilt binary: makepkg shouldn't make an abu-bin-debug package from it
url='https://github.com/kvm404/auren-browser-use'
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('abu')
conflicts=('abu')
source=("abu-v$pkgver-x86_64-linux.tar.gz::$url/releases/download/v$pkgver/abu-v$pkgver-x86_64-linux.tar.gz")
sha256sums=('7f5bee221f364f947ee6a40f42e8f7ba749fdf7a6e801a99e6063677ad3d0b65')

package() {
  cd "abu-v$pkgver-x86_64-linux"
  install -Dm755 abu "$pkgdir/usr/bin/abu"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/abu/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/abu/README.md"
}
