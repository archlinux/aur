# Contributor: Nguyễn Quang Minh <minhnbnt at gmail dot com>

pkgname=opencode-rune-bin
pkgver=0.0.0-dev-581 # datasource=github-tags depName=anomalyco/opencode-rune
pkgver=${pkgver//-/_}
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client and embeddable Rune session crates'
provides=('opencode-rune')
conflicts=('opencode-rune')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++.so' 'opencode')
arch=('aarch64' 'x86_64')
url='https://github.com/anomalyco/opencode-rune'
license=('MIT')

_pkgver=${pkgver//_/-}
source_aarch64=("${url}/releases/download/v${_pkgver}/OpenCode-Rune-${_pkgver}-linux-arm64.AppImage")
source_x86_64=("${url}/releases/download/v${_pkgver}/OpenCode-Rune-${_pkgver}-linux-x64.AppImage")

sha256sums_aarch64=('be19be08901d7a59fb31a9d0a39a38cda2fac3a8a6ef7cc965dbd1ae697581ec')
sha256sums_x86_64=('fa91247ba8c8a57d8e85cffd5e4c6eb20e3f82e7943f4f799ca2d3e710dfe7d6')

package() {

	chmod +x *.AppImage
	./*.AppImage --appimage-extract

	cd squashfs-root

	mkdir -p "$pkgdir/usr/share"
	cp -r ./usr/share/* "$pkgdir/usr/share"
	install -Dm755 "usr/bin/opencode-rune" "$pkgdir/usr/bin/opencode-rune"

	rm $pkgdir/usr/share/opencode-rune/{opencode-cli,opencode-cli.version}

	mkdir -p "$pkgdir/usr/share/licenses/${pkgname}"
	ln -srf "$pkgdir/usr/share/doc/opencode-rune/LICENSE" "$pkgdir/usr/share/licenses/${pkgname}"
}
