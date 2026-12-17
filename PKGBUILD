# Maintainer: Alexis Rossfelder <alexis.aur@liteapp.fr>
pkgname=streaming-lan-cast
pkgver=0.6.4
pkgrel=1
pkgdesc="Local helper that casts the video in a browser tab to DLNA/UPnP and Google Cast devices (pairs with the Streaming LAN Cast browser extension)"
arch=('any')
url="https://fabriziosantidev.github.io/streaming-lan-cast/"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=('ffmpeg' 'python' 'python-curl_cffi' 'python-pychromecast' 'python-requests'
         'python-zeroconf' 'streamlink' 'yt-dlp')
optdepends=('python-jeepney: keep the desktop from suspending or locking while casting')
install=$pkgname.install
# Tagged source, not the project's curl|bash installer: that one builds a per-user pip venv and
# lets the helper replace itself. Here the dependencies are Arch packages and pacman does the
# updating, so the unit and wrapper set SLC_AUTO_UPDATE=0 (what the project's PACKAGING.md asks
# of a distribution package).
source=("$pkgname-$pkgver.tar.gz::https://github.com/fabriziosantidev/streaming-lan-cast/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname.service"
        "$pkgname.sh")
sha256sums=('a31a45703f5c11b31df2eaac5a611c462d1236358f5121eb81f1bc019b382205'
            '39a79fffd96be55ae88ac943873ee6ad81103427c68c13f35e20a0057909c374'
            'ae1f3f69e9509dcd90c6b7d1c0f5c5ef780f3f15123d91b77d9efaf13634695c')

check() {
	cd "$srcdir/$pkgname-$pkgver"
	python -m py_compile helper/streaming-lan-cast-helper.py
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -Dm644 helper/streaming-lan-cast-helper.py \
		"$pkgdir/usr/lib/$pkgname/streaming-lan-cast-helper.py"
	install -Dm755 "$srcdir/$pkgname.sh" "$pkgdir/usr/bin/streaming-lan-cast-helper"
	install -Dm644 "$srcdir/$pkgname.service" "$pkgdir/usr/lib/systemd/user/$pkgname.service"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md PRIVACY.md SECURITY.md THIRD-PARTY.md -t "$pkgdir/usr/share/doc/$pkgname"
}
