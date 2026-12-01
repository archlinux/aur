# Maintainer: Jenrikku (JkKU)
pkgname=autumn
pkgver=0.1.1
pkgrel=1
pkgdesc="A WIP 3D Land stage editor."
arch=('x86_64' 'aarch64')
url="https://github.com/Jenrikku/Autumn"
license=('GPL-3.0-only')
depends=('dotnet-runtime>=10.0' 'hicolor-icon-theme' 'glfw')
makedepends=('dotnet-sdk-10.0' 'git')
source=("git+https://github.com/Jenrikku/Autumn.git#tag=v$pkgver"
        "autumn.desktop"
        "autumn.svg")
sha256sums=('f585fc95e802ba28536ba632022ca618579ded3093143af027f3b134f5b75e5a'
            'b4aab3c4c51b1b4940ca8dcdc7eadca0a85be47f538a6b0bf1edf4486808bf25'
            '20e9908698469cdd00e397fe4b0858f854f6611589b5f935f6dc208b59530e98')
options=(!strip !debug)

prepare() {
	cd "Autumn"
	git submodule update --init --recursive
}

build() {
	cd "Autumn"
	export DOTNET_CLI_TELEMETRY_OPTOUT=1

	[[ "$CARCH" == "x86_64" ]] && _runtime="linux-x64" || _runtime="linux-arm64"
	dotnet publish -c Release -r $_runtime -o "$srcdir/publish" -p Version=$pkgver -p DebugSymbols=false ./Autumn
}

package() {
	install -d "$pkgdir/usr/share/autumn/"
	install -d "$pkgdir/usr/bin/"

	cp -R publish/* "$pkgdir/usr/share/autumn/"

	install -D autumn.desktop "$pkgdir/usr/share/applications/autumn.desktop"
	install -D autumn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/autumn.svg"

	ln -s "/usr/share/autumn/Autumn" "$pkgdir/usr/bin/autumn"
}
