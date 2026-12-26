# Maintainer: tocic <tocic at protonmail dot ch>

pkgname=uni-algo
pkgver=1.2.0
pkgrel=2
pkgdesc="Unicode Algorithms Implementation for C/C++"
arch=("x86_64")
url="https://github.com/uni-algo/uni-algo"
license=("Unlicense OR MIT")
depends=("libgcc" "libstdc++")
makedepends=("cmake" "git")
_tag=56710d1297be7db7bbac6d577aedc87ee686334b # git rev-parse v${pkgver}
source=("${pkgname}-${pkgver}::git+https://github.com/uni-algo/uni-algo.git#tag=${_tag}?signed")
b2sums=("0a9950f30dfeaefed440faa284a413ca75eb961ddd8cb3c262b63c9f3b84d4eedd95c329992f3024ca8f7deabb56c326dd53ce7c6e6eb8c1a68e7e570842487a")
validpgpkeys=(
  "5AEDD63DC46F1A7DFC48BA8652A277DA1DBC00DE" # mg152 <mg152git@gmail.com>, retrieved from https://github.com/mg152.gpg
)

pkgver() {
  git -C "${pkgname}-${pkgver}" describe --tags \
    | sed 's/^v//'
}

build() {
  cmake -B "build/" -S "${pkgname}-${pkgver}" \
    -D BUILD_SHARED_LIBS:BOOL="ON" \
    -D CMAKE_INSTALL_PREFIX:PATH="/usr/" \
    -Wno-dev

  cmake --build "build/"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build/"

  install -D --target-directory="${pkgdir}/usr/share/licenses/${pkgname}/" \
    --mode=644 \
    "${pkgname}-${pkgver}/LICENSE.md"
}
