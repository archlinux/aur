# Maintainer: Mahan Nasseri <mahisokhary@gmai.com>

pkgname=prism-download-manager
pkgver=1.4.5
pkgrel=1
pkgdesc='The fast, beautiful, open-source download manager'
arch=( 'x86_64' 'aarch64' )
url="https://github.com/FortoGraphy/$pkgname"
license=( 'MIT' )
conflicts=( "$pkgname" )
depends=(
	'glibc'
	'libgcc'
	'glib2'
	'gtk3'
	'gdk-pixbuf2'
	'cairo'
	'dbus'
	'openssl'
	'libsoup3'
	'webkit2gtk-4.1'
	'libayatana-appindicator'
	'hicolor-icon-theme'
)
makedepends=(
	'npm'
	'cargo'
	'rust'
)
source=(
	"$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
	"prism.desktop"
)
sha256sums=(
	'da084c75ad2404c9bedf3cce23bc572489b9a5b52bf481e4190f4cd4a476f84a'
	'8b98df76988f3337ab3f14fa8417c792a40a25c3274494ba532e9475a3079dc6'
)

build() {
	cd $pkgname-$pkgver

	npm ci --prefix extension --no-audit --no-fund
	npm run build --prefix extension
	npm ci --prefix app --no-audit --no-fund

	node scripts/build-sidecar.mjs
	cd app
	npx tauri build --no-bundle
}

check() {
	cd $pkgname-$pkgver/app
	npm test
}

package() {
	cd $pkgname-$pkgver
	install -Dm755 "target/release/prism" -t "$pkgdir/usr/bin/"
	install -Dm755 "target/release/prism-native-host" -t "$pkgdir/usr/bin/"

	# Desktop File
	install -Dm644 "$srcdir/prism.desktop" -t "$pkgdir/usr/share/applications/"

	# Icons
	install -Dm644 "assets/brand/tauri-icons/32x32.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/prism.png"
	install -Dm644 "assets/brand/tauri-icons/128x128.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/prism.png"
	install -Dm644 "assets/brand/tauri-icons/128x128@2x.png" "$pkgdir/usr/share/icons/hicolor/256x256@2/apps/prism.png"

	# Browser extensions
	install -d "$pkgdir/usr/lib/Prism/extension/"
	cp -a extension/build/{firefox,chromium} "$pkgdir/usr/lib/Prism/extension"
}

