# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>
# Former maintainer: realroot <scorpion2185@protonmail.com>
# Former maintainer: Yvaniak <ewen at philippot dot biz>
# Contributor: éclairevoyant

pkgname=nemo-qml-plugin-dbus-qt5
pkgver=2.1.39
pkgrel=1
pkgdesc="Provides types to access D-Bus from QML"
arch=(x86_64 aarch64)
url="https://github.com/sailfishos/nemo-qml-plugin-dbus"
license=(LGPL2.1)
depends=(qt5-declarative)
conflicts=("nemo-qml-plugin-dbus")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('706f38689a2876250f380d497284b7e2301f0f32b1deefbf6db45e18ae3048748f3020096d5ccc13927f98a1e3abb70fa38da8894d1999e4897fca5e61f2bb0b')

build() {
	cd "nemo-qml-plugin-dbus-$pkgver"
	qmake src
	make
}

package() {
	make -C "nemo-qml-plugin-dbus-$pkgver" INSTALL_ROOT="$pkgdir" install
}
