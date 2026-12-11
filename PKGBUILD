# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=fw-fanctrl-gui
pkgver=0.1.1
pkgrel=1
pkgdesc="Graphical fan curve editor and tray controller for fw-fanctrl on Framework laptops"
arch=('x86_64')
url="https://github.com/jslay88/fw-fanctrl-gui"
license=('MIT')
depends=('fw-fanctrl' 'hicolor-icon-theme' 'gtk3' 'dbus' 'glib2' 'gdk-pixbuf2' 'libsoup3' 'webkit2gtk-4.1'
	 'cairo' 'libgcc' 'glibc')
makedepends=('cargo' 'cargo-tauri' 'npm' 'typescript')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b68901eed8f76c5ca11a802807a4390891193330b6c486e801f1d08562f37ed3')

prepare() {
	cd "$srcdir/$pkgname-$pkgver/src-tauri"
	export RUSTUP_DEFAULT=stable
	cargo fetch --locked --target host-tuple
	cd "$srcdir/$pkgname-$pkgver"
	export npm_config_cache="${srcdir}/npm-cache"
	export npm_config_init_module="${srcdir}/.npm-init.js"
	export npm_config_userconfig="${srcdir}/.npmrc"
	npm ci

}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export npm_config_cache="${srcdir}/npm-cache"
	export npm_config_init_module="${srcdir}/.npm-init.js"
	export npm_config_userconfig="${srcdir}/.npmrc"
	export npm_config_prefer_offline=true
	cargo-tauri build -b deb -t "$(rustc -vV | sed -n 's/host: //p')"
	cargo-tauri bundle -b deb -t "$(rustc -vV | sed -n 's/host: //p')"
}

check() {
	cd "$pkgname-$pkgver"
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -Dm755 src-tauri/target/"$(rustc -vV | sed -n 's/host: //p')"/release/fw-fanctrl-gui "$pkgdir/usr/bin/fw-fanctrl-gui"
	install -Dm644 src-tauri/target/"$(rustc -vV | sed -n 's/host: //p')"/release/bundle/deb/${pkgname}_${pkgver}_amd64/data/usr/share/applications/fw-fanctrl-gui.desktop "${pkgdir}/usr/share/applications/fw-fanctrl-gui.desktop"
	cd "$srcdir/$pkgname-$pkgver/src-tauri/icons"
	for _size1 in {32,64,128,256}
	do
		_size2=${_size1}
		[[ $_size1 = 256 ]] && _size1=128 && _size2=128@2x
		install -Dm644 ${_size1}x${_size2}.png "$pkgdir/usr/share/icons/hicolor/${_size1}x${_size2/x/}/apps/fw-fanctrl-gui.png"
	done

	install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"

}
