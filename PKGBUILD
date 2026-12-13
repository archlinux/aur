# Maintainer: Dario Banfi <hello@dariobanfi.com>

pkgname=anthropic-cli-bin
_pkgname=anthropic-cli
pkgver=2.14.1
pkgrel=1
pkgdesc="The official CLI for the Claude API (ant)"
arch=('x86_64' 'aarch64' 'i686' 'armv6h')
url="https://github.com/anthropics/anthropic-cli"
license=('MIT')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" 'ant')
options=('!strip' '!debug')

_relurl="$url/releases/download/v$pkgver"

source=("LICENSE-$pkgver::https://raw.githubusercontent.com/anthropics/$_pkgname/v$pkgver/LICENSE")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_relurl/ant_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_relurl/ant_${pkgver}_linux_arm64.tar.gz")
source_i686=("$_pkgname-$pkgver-i686.tar.gz::$_relurl/ant_${pkgver}_linux_386.tar.gz")
source_armv6h=("$_pkgname-$pkgver-armv6h.tar.gz::$_relurl/ant_${pkgver}_linux_armv6.tar.gz")

sha256sums=('7fc343be7ec189b803c1872267cbaf0381b12ffdb22d972b8ea7b21b262ba563')
sha256sums_x86_64=('da9d7a75d360b7166d416ecb1518e6cc8346f0f4b6933a63ead0827f411dcff4')
sha256sums_aarch64=('eb72a71f634df4af1607fe1812152ae84b84c313d9191a39977bb4598a6c230f')
sha256sums_i686=('fe3507a862cd96740b2499753b5a24df9c6963d25ca0f1f84c732706e4d3bbf0')
sha256sums_armv6h=('d8574ba7f5c9c0a6b1f9780aa58af2f1916d17aec3105440c5ac7b011ef68654')

package() {
	install -Dm755 "$srcdir/ant" "$pkgdir/usr/bin/ant"

	# Completions are sourced, not executed; drop upstream's shebangs so they
	# are not mistaken for scripts requiring bash/fish at runtime.
	sed '1{/^#!/d}' "$srcdir/completions/ant.bash" |
		install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/ant"
	sed '1{/^#!/d}' "$srcdir/completions/ant.fish" |
		install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/ant.fish"
	install -Dm644 "$srcdir/completions/ant.zsh" \
		"$pkgdir/usr/share/zsh/site-functions/_ant"

	install -Dm644 "$srcdir/man/man1/ant.1.gz" \
		"$pkgdir/usr/share/man/man1/ant.1.gz"

	install -Dm644 "$srcdir/LICENSE-$pkgver" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
