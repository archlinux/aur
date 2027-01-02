# Maintainer: Igor Tolmachev <me@igorek.dev>
pkgname=v2rs-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="A small CLI for managing xray proxy"
arch=('x86_64')
url="https://git.igorek.dev/igorechek06/v2rs"
license=('GPL-3.0-or-later')
depends=('systemd' 'iproute2' 'gcc-libs' 'glibc')
optdepends=(
	'xray: system xray and geo files (v2rs xray sync system, v2rs geo sync system)'
	'openresolv: resolvconf dns provider without systemd-resolved'
)
provides=("v2rs=$pkgver")
conflicts=('v2rs')
install=v2rs.install
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/linux-x86-64.tar.gz")
sha256sums_x86_64=('3b6ba87d6afbf1bae2651428d9db9c0f18030da5e1789edac12db2d3f06b0b85')

package() {
	install -Dm755 "$srcdir/v2rs" "$pkgdir/usr/bin/v2rs"
	install -Dm644 "$srcdir/v2rs.service" "$pkgdir/usr/lib/systemd/system/v2rs.service"

	local PATH="$pkgdir/usr/bin:$PATH"
	COMPLETE=bash v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/v2rs"
	COMPLETE=zsh v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_v2rs"
	COMPLETE=fish v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/v2rs.fish"
}
