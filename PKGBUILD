# Maintainer: Miguel Ángel López Vicente <miguel.angel.lopez.vicente at gmail dot com>

pkgname=qspanishtv
pkgver=0.1.0
pkgrel=1
pkgdesc="Televisión española en directo con plugins y PiP nativo para KDE"
arch=('x86_64' 'aarch64')
url="https://github.com/miguelangellv/qspanishtv"
license=('MIT')
depends=('hicolor-icon-theme' 'qt6-base' 'qt6-multimedia' 'qt6-svg')
makedepends=('cmake' 'ninja')
# No se empaqueta ninguna biblioteca Qt: los plugins de canal son módulos .so
# cargados en tiempo de ejecución y deben enlazar dinámicamente contra la Qt 6
# compartida del sistema (qt6-base, qt6-multimedia, qt6-svg).
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('dac939764d9938d5df6a072915ee7d47a2a937dcfdeb628923efd600073255df')

build() {
  cd "$pkgname-$pkgver"
  cmake -S . -B build \
    -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_SKIP_INSTALL_RPATH=ON
  cmake --build build
}

package() {
  cd "$pkgname-$pkgver"
  DESTDIR="$pkgdir" cmake --install build

  # CMake ya instala el lanzador, el icono y la licencia; se comprueban aquí
  # para que un fallo de empaquetado no genere un paquete sin entrada de menú.
  test -x "$pkgdir/usr/bin/qspanishtv"
  test -f "$pkgdir/usr/share/applications/qspanishtv.desktop"
  test -f "$pkgdir/usr/share/icons/hicolor/scalable/apps/qspanishtv.svg"
  test -f "$pkgdir/usr/share/licenses/qspanishtv/LICENSE"
}
