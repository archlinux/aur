# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=kwin-alt-shift-plugin-git
pkgver=1.0.0.r0.g83a27dc
pkgrel=1
pkgdesc='KWin plugin to switch keyboard layouts with Left Alt+Shift on Wayland'
arch=(x86_64)
url='https://github.com/Azq2/kwin-alt-shift-plugin'
license=(MIT)
depends=(kwin qt6-base glibc libstdc++)
makedepends=(cmake extra-cmake-modules git vulkan-headers)
checkdepends=(qt6-tools)
provides=("kwin-alt-shift-plugin=$pkgver")
conflicts=(kwin-alt-shift-plugin)
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd kwin-alt-shift-plugin
	git describe --long --tags --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
	cmake -B build -S kwin-alt-shift-plugin \
		-DCMAKE_BUILD_TYPE=RelWithDebInfo \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build --parallel "$(nproc)"
}

check() {
	local version
	version=$(awk -F'"' '/^#define KWIN_PLUGIN_VERSION_STRING / {print $2}' /usr/include/kwin/config-kwin.h)
	/usr/lib/qt6/bin/qtplugininfo "$srcdir/build/bin/kwin/plugins/AltShiftPlugin.so" |
		grep -F "IID \"org.kde.kwin.PluginFactoryInterface$version\""
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 kwin-alt-shift-plugin/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
