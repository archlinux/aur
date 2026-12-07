# Maintainer: SelfRef <arch@selfref.dev>

_pkgbase=silverspoon
pkgname="$_pkgbase-git"
pkgver=1.6.0.r1.g0dac89c
pkgrel=1
pkgdesc="Bulk downloader for file hosts used by FitGirl Repacks, SteamRIP and similar sites"
arch=('any')
url="https://github.com/billysams21/SilverSpoon"
license=('GPL-3.0-only')
depends=('python' 'python-pyqt6' 'python-curl_cffi' 'python-nodriver')
optdepends=(
	'chromium: solving Cloudflare checks (FuckingFast, DataNodes, BZZHR); any Chromium-based browser works'
	'7zip: auto-extraction of downloaded archives'
)
makedepends=('git')
checkdepends=('7zip')
provides=("$_pkgbase")
conflicts=("$_pkgbase")
source=("$_pkgbase::git+$url.git"
	"$_pkgbase.desktop")
sha256sums=('SKIP'
            'fbf8d1137b25e4be85472724153da66dc19ea239daef3a0a41ab4c24a5a48429')

pkgver() {
	cd "$_pkgbase"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

check() {
	cd "$_pkgbase"
	for t in test_*.py; do
		python "$t"
	done
}

package() {
	cd "$_pkgbase"
	local _dir="$pkgdir/usr/share/$_pkgbase"
	install -Dm0644 -t "$_dir" $(ls *.py | grep -v '^test_') SilverSpoon.png SilverSpoon.ico
	install -Dm0644 -t "$_dir/theme_assets" theme_assets/*
	python -m compileall -q -s "$pkgdir" -p / "$_dir"

	install -dm0755 "$pkgdir/usr/bin"
	printf '#!/bin/sh\nexec python /usr/share/%s/pyqt_downloader.py "$@"\n' "$_pkgbase" > "$pkgdir/usr/bin/$_pkgbase"
	chmod 0755 "$pkgdir/usr/bin/$_pkgbase"

	install -Dm0644 "$srcdir/$_pkgbase.desktop" "$pkgdir/usr/share/applications/$_pkgbase.desktop"
	install -Dm0644 SilverSpoon.png "$pkgdir/usr/share/pixmaps/$_pkgbase.png"
	install -Dm0644 -t "$pkgdir/usr/share/doc/$_pkgbase" README.md CHANGELOG.md
}
