# Maintainer: Olivier Sobrie <olivier@sobrie.be>
pkgname=unifi-doorbell-notifier
pkgver=1.0.0
pkgrel=1
pkgdesc='Desktop notification and sound when a UniFi Protect doorbell rings'
arch=('any')
url='https://github.com/oso/unifi-doorbell-notifier'
license=('GPL-2.0-or-later')
depends=('python' 'python-aiohttp' 'libnotify')
makedepends=('python-build' 'python-installer' 'python-hatchling')
optdepends=(
	'pipewire-audio: play the ring sound with pw-play'
	'libpulse: play the ring sound with paplay'
	'sound-theme-freedesktop: default ring sound'
)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('b07b80689b773bd80cab17ce0d763fc8649bb669301911a289e0334be997e57a')

build() {
	cd "$pkgname-$pkgver"
	python -m build --wheel --no-isolation
}

package() {
	cd "$pkgname-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 systemd/$pkgname.service \
		"$pkgdir/usr/lib/systemd/user/$pkgname.service"
	install -Dm644 config.example.toml \
		"$pkgdir/usr/share/doc/$pkgname/config.example.toml"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 man/$pkgname.1 "$pkgdir/usr/share/man/man1/$pkgname.1"
}
