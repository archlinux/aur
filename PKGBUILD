# Maintainer: Jenrikku (JkKU)
pkgname=autumn-git
pkgver=r617.8c7456d
pkgrel=1
pkgdesc="A WIP 3D Land stage editor."
arch=('x86_64' 'aarch64')
url="https://github.com/Jenrikku/Autumn"
license=('GPL-3.0-only')
depends=('dotnet-runtime>=10.0' 'hicolor-icon-theme' 'glfw')
makedepends=('dotnet-sdk-10.0' 'git')
provides=('autumn')
conflicts=('autumn')
source=("git+https://github.com/Jenrikku/Autumn.git"
        "autumn.desktop"
        "autumn.svg")
sha256sums=('SKIP'
            'b4aab3c4c51b1b4940ca8dcdc7eadca0a85be47f538a6b0bf1edf4486808bf25'
            '20e9908698469cdd00e397fe4b0858f854f6611589b5f935f6dc208b59530e98')
options=(!strip !debug)

prepare() {
	cd "Autumn"
	git submodule update --init --recursive
}

pkgver() {
	cd "Autumn"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "Autumn"
	export DOTNET_CLI_TELEMETRY_OPTOUT=1

	[[ "$CARCH" == "x86_64" ]] && _runtime="linux-x64" || _runtime="linux-arm64"
	dotnet publish -c Release -r $_runtime -o "$srcdir/publish" -p Version=0 ./Autumn

	cd "$srcdir/publish/"
	rm *.pdb
}

package() {
	install -d "$pkgdir/usr/share/autumn/"
	install -d "$pkgdir/usr/bin/"

	cp -R publish/* "$pkgdir/usr/share/autumn/"

	install -D autumn.desktop "$pkgdir/usr/share/applications/autumn.desktop"
	install -D autumn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/autumn.svg"

	ln -s "/usr/share/autumn/Autumn" "$pkgdir/usr/bin/autumn"
}
