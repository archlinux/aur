# Maintainer: Zach <zach@brohn.se>
pkgname='zshell'
pkgver=0.5.0.r84.gfff236c
pkgrel=1
pkgdesc='Feature-rich desktop shell'
arch=('x86_64')
url='https://git.zach-dev.cc/zach/z-bar-qt'
license=('GPL-3.0-only')
depends=('python' 'python-pillow' 'python-materialyoucolor' 'python-typer' 'python-jinja'
	'libnotify' 'swappy' 'wl-clipboard' 'cliphist' 'python-fonttools'
	'qt6-base' 'qt6-declarative' 'qt6-canvaspainter' 'quickshell-git'
	'ffmpeg' 'libva' 'libpipewire' 'mpv' 'aubio' 'cmark-gfm' 'tree-sitter'
	'libqalculate' 'jkqtplotter' 'libimagequant' 'libavif')
optdepends=(
	'nuitka: if installed at build time, zshell-cli is compiled standalone, bundling the python-* deps'
	'app2unit: run launcher apps in systemd user scopes (launcher.uwsm)'
	'dconf: GTK dark/light mode sync (gsettings)'
	'brightnessctl: brightness control'
	'ddcutil: DDC monitor brightness control'
	'networkmanager: network widget (nmcli)'
)
# Optional: install nuitka (AUR) before building and CMake will compile zshell-cli
# as a standalone binary bundling the python deps; otherwise a wheel is installed
# and the python-* packages in depends are used at runtime.
makedepends=('python-build' 'python-installer' 'python-hatch' 'python-hatch-vcs' 'cargo' 'rust' 'cmake' 'ninja' 'git')
source=("$pkgname::git+$url.git#branch=main")
options=('!lto')
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/$pkgname"
	git describe --long --tags --abbrev=7 --exclude='*[a-zA-Z][a-zA-Z]*' |
		sed -E 's/^[^0-9]*//;s/([^-]*-g)/r\1/;s/-/./g'
}

build() {
	cd "${srcdir}/${pkgname}/zshell-img-tools"
	cargo build --release

	cd "${srcdir}/${pkgname}"
	cmake -B build -G Ninja \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/ \
		-DENABLE_MODULES="plugin;shell;cli;m3shapes"
	cmake --build build
}

package() {
	cd "${srcdir}/${pkgname}"
	DESTDIR="$pkgdir" cmake --install build

	install -Dm755 \
		"${srcdir}/${pkgname}/zshell-img-tools/target/release/zshell-img-tools" \
		"${pkgdir}/usr/bin/zshell-img-tools"
}
