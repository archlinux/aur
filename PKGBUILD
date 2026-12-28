# Maintainer: ELECTRO
pkgname=tempest-selinux-manager
pkgver=0.0.1
pkgrel=1
pkgdesc='Qt Quick frontend for the TEMPEST SELinux utilities'
url='https://github.com/ItzELECTR0/tempest-selinux'
arch=(x86_64)
license=('GPL-2.0-only')
depends=(qt6-base 'qt6-declarative>=6.10' qt6-svg polkit libselinux glibc libgcc libstdc++)
makedepends=('zig>=0.17' cmake ninja)
checkdepends=(desktop-file-utils)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.xz")
sha256sums=('0694b25fcb37da2f15f4efad3ea1d1d33365a4d9dfb36f06396dd33eedde2871')

prepare() {
    cp "$srcdir/$pkgname-$pkgver/CMakeLists.txt" .
    cp "$srcdir/$pkgname-$pkgver/build.zig" .
    cp "$srcdir/$pkgname-$pkgver/sources.sha256" .
    (cd "$srcdir/$pkgname-$pkgver" && sha256sum --strict -c "$srcdir/sources.sha256")
    mkdir -p core/src app ui tests data
    cp "$srcdir/$pkgname-$pkgver"/core/src/core.{h,zig} core/src/
    cp "$srcdir/$pkgname-$pkgver"/app/*.{cpp,h} app/
    cp "$srcdir/$pkgname-$pkgver"/ui/{*.qml,qmldir} ui/
    cp "$srcdir/$pkgname-$pkgver"/data/net.electris.TEMPEST.{svg,desktop} data/
    cp "$srcdir/$pkgname-$pkgver"/tests/{mock,bridge_test.cpp,appearance_test.cpp} tests/
}

build() {
    cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build --parallel 3
}

check() {
    zig build test -j4
    ctest --test-dir build --output-on-failure
    desktop-file-validate data/net.electris.TEMPEST.desktop
}

package() {
    depends+=('tempest-selinux-utils>=0.0.1')
    DESTDIR="$pkgdir" cmake --install build
}
