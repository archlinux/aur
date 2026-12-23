# Maintainer: Nathan Chere <aur at nathanchere dot com dot au>
# Contributor: Alexander Fasching <fasching.a91@gmail.com>
# Contributor: Alexander F. Rødseth <xyproto@archlinux.org>

pkgname=python-pyxel
pkgver=3.0.8
pkgrel=1
pkgdesc='Retro game development environment'
arch=('i686' 'x86_64')
url='https://github.com/kitao/pyxel'
license=('MIT')
depends=('gcc-libs' 'glibc' 'python' 'sdl2')
optdepends=('pyinstaller')
makedepends=('cargo-nightly' 'clang' 'patchelf' 'python-installer' 'python-maturin')
source=("pyxel-$pkgver.tar.gz::https://github.com/kitao/pyxel/archive/v$pkgver.tar.gz")
sha256sums=('66d8064542ec67efc8b16a09d8518d1c6c2b32dcd27446fa99b87930897597ba')

options=('!debug')

build() {
  cd "pyxel-$pkgver/python"
  cp ../README.md ../LICENSE pyxel/
  maturin build --locked --release --features sdl2_dynamic --compatibility linux -o ../dist
}

package() {
  cd pyxel-$pkgver/python

  python -m installer --destdir="$pkgdir" ../dist/*.whl
  install -Dm644 ../LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
