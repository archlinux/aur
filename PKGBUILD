# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=ui-craft
pkgname=$_pkgname-bin
pkgver=1.0.22
pkgrel=1
pkgdesc='Installer CLI for the UI Craft design system for AI coding agents'
arch=('x86_64' 'aarch64')
url='https://github.com/educlopez/ui-craft'
license=('MIT')
optdepends=('npm: npx runtime used by the MCP-gate and detector components')
provides=("ui-craft=$pkgver")
conflicts=('ui-craft')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9af83699986430b39052bbc04366bc036bdd2dacba52e754dae83de796e35cfb')
sha256sums_aarch64=('51297f1a51667cfbeade7b8c7e1dd9fdb1fdd8cf75348f006e4526cc67d1dae2')
options=('!debug')

package() {
	install -Dm755 ui-craft "$pkgdir/usr/bin/ui-craft"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
