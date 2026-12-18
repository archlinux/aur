# Contributor: Nguyễn Quang Minh <minhnbnt at gmail dot com>

pkgname=netbird-ui-bin
pkgver=0.85.2 # datasource=github-releases depName=netbirdio/netbird
pkgrel=1
pkgdesc='Official GUI for the Netbird client'
arch=('aarch64' 'x86_64')
url='https://netbird.io'
license=('BSD-3-Clause AND AGPL-3.0-only')
provides=('netbird-ui')

depends=(
	'glib2'
	'glibc'
	'libcairo.so=2-64'
	'libgtk-4.so=1-64'
	'libsoup-3.0.so=0-64'
	'libwebkitgtk-6.0.so=4-64'
	'libx11'
	'netbird'
)

source=(
	"netbird.desktop"
	"netbird.png"
)

_url="https://github.com/netbirdio/netbird/releases/download"
source_aarch64=("${_url}/v${pkgver}/netbird-ui-linux_${pkgver}_linux_arm64.tar.gz")
source_x86_64=("${_url}/v${pkgver}/netbird-ui-linux_${pkgver}_linux_amd64.tar.gz")

sha256sums=('2497362332dd3330c835e140549dd670f4097923a7000030dd30a443818055bc'
            '71b133636e91eb67f221f64592f64fa04a3b2337f4d616be36492efae0cff643')
sha256sums_aarch64=('2fe4d936ccf3e1f7ead27e9b52b9a911048047e6290b573016b9a87234636ec5')
sha256sums_x86_64=('a4f40a715ac4bee1c86e730bb92db0638d75dab2c996941a276c299c9dbac665')

package() {

	install -Dm644 "netbird.desktop" "$pkgdir/usr/share/applications/netbird.desktop"
	install -Dm644 "netbird.png" "$pkgdir/usr/share/pixmaps/netbird.png"
	install -Dm755 "netbird-ui" "$pkgdir/usr/bin/netbird-ui"

	local license_dir="$pkgdir/usr/share/licenses/$pkgname/"

	mkdir -p $license_dir
	cp -r LICENSE* $license_dir
}
