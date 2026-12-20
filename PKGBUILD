# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=fw-fanctrl-gui
pkgver=0.2.0
pkgrel=1
pkgdesc="Graphical fan curve editor and tray controller for fw-fanctrl on Framework laptops"
arch=('x86_64')
url="https://github.com/jslay88/fw-fanctrl-gui"
license=('MIT')
depends=('libxcb' 'libgcc' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11' 'glibc' 'fw-fanctrl')
makedepends=('cargo' 'fontconfig')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f276722b4a72709ebeb4f720f4f9c047932655c2747c6b714cbffef51e94e8d1')

prepare() {
	cd "$srcdir/$pkgname-$pkgver"
	export RUSTUP_DEFAULT=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CXXFLAGS+=" -ffat-lto-objcets"
	export CFLAGS+=" -ffat-lto-objects"
	cargo build --frozen --release --all-features
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -Dm755 target/release/${pkgname} "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 packaging/${pkgname}.desktop "${pkgdir}/usr/share/applications/${pkgname}.desktop"
	cd "$srcdir/$pkgname-$pkgver/assets/icons"
	for _size1 in {32,64,128,256}
	do
		_size2=${_size1}
		[[ $_size1 = 256 ]] && _size1=128 && _size2=128@2x
		install -Dm644 ${_size1}x${_size2}.png "$pkgdir/usr/share/icons/hicolor/${_size1}x${_size2/x/}/apps/fw-fanctrl-gui.png"
	done

	install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
