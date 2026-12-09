# Maintainer: Konstantin Liberty <jon9097 at gmail dot com>

pkgname=obs-branch-output
pkgver=1.1.2
pkgrel=1
pkgdesc="OBS Studio plugin: Branch Output filter (per-source/scene streaming & recording)"
arch=('x86_64' 'aarch64')
url="https://github.com/OPENSPHERE-Inc/branch-output"
license=('GPL-2.0-only')
depends=('obs-studio')
makedepends=('cmake' 'ninja' 'git' 'gcc')
conflicts=('obs-branch-output-bin')

source=("$pkgname-$pkgver.tar.gz::https://github.com/OPENSPHERE-Inc/branch-output/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('7be19e3ca472b693bf6d37f3935415945ef7abbbfc63323ccbb1145a6ab341ff5b1a03ee2ba8f33866035b74701003af42bb20bb020ae874188bbd3e7f22f246')

build() {
  cmake -S "branch-output-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
