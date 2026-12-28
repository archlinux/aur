# Contributor: Nguyễn Quang Minh <minhnbnt at gmail dot com>

pkgname=netbird-ui-bin
pkgver=0.86.1 # datasource=github-releases depName=netbirdio/netbird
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

_url="https://github.com/netbirdio/netbird"
source=(
	"policy_${pkgver}::${_url}/raw/refs/tags/v${pkgver}/client/ui/build/linux/polkit/io.netbird.settings.policy"
	"netbird_${pkgver}.desktop::${_url}/raw/refs/tags/v${pkgver}/client/ui/build/linux/netbird.desktop"
	"netbird_${pkgver}.png::${_url}/raw/refs/tags/v${pkgver}/client/ui/assets/netbird.png"
)
source_aarch64=("${_url}/releases/download/v${pkgver}/netbird-ui-linux_${pkgver}_linux_arm64.tar.gz")
source_x86_64=("${_url}/releases/download/v${pkgver}/netbird-ui-linux_${pkgver}_linux_amd64.tar.gz")

sha256sums=('859a031b0eb294d58354a0b709dfc1aa5023c26552bf5166816d2deed09370e0'
            '8fae5e80d9152839e5505d5b90b33acfadadef4862a2d1d2753ac5f44955c391'
            '71b133636e91eb67f221f64592f64fa04a3b2337f4d616be36492efae0cff643')
sha256sums_aarch64=('1b6cb03660af8c7b161af7c5415e8406b12ee0becf69f4f0615592767c24fde6')
sha256sums_x86_64=('98a8ef6f410c3848ff791c36208e8bfab72ab706bf4faea6c4007bd61949c0e9')

package() {

	install -Dm644 "policy_${pkgver}" "$pkgdir/usr/share/polkit-1/actions/io.netbird.settings.policy"
	install -Dm644 "netbird_${pkgver}.desktop" "$pkgdir/usr/share/applications/org.wails.netbird.desktop"
	install -Dm644 "netbird_${pkgver}.png" "$pkgdir/usr/share/pixmaps/netbird.png"

	install -Dm755 "netbird-ui" "$pkgdir/usr/bin/netbird-ui"

	local license_dir="$pkgdir/usr/share/licenses/$pkgname/"

	mkdir -p $license_dir
	cp -r LICENSES/* $license_dir

	chmod 644 -R $license_dir/*
}
