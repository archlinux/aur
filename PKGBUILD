# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=slit-scan
pkgver=0.3.0
pkgrel=1
# Hekate, the command-line parser, is a git submodule, and GitHub's
# tag tarballs leave submodules out: it is fetched on its own, at
# the hekate release the slit-scan release records. `make
# aur-prepare` sets this from the submodule.
_hekate_tag=v0.1.1
pkgdesc="Streaming slit-scan animations from images, videos and a camera"
arch=('x86_64' 'aarch64')
url="https://github.com/flajann2/slit-scan-cpp"
license=('MIT')
depends=('gtkmm-4.0' 'opencv' 'yaml-cpp' 'libzip' 'ffmpeg' 'freetype2'
         'glibmm-2.68' 'libsigc++-3.0' 'gcc-libs' 'glibc')
# Arch's OpenCV CMake config references the VTK and HDF5 targets, so
# find_package(OpenCV) fails without them at build time.
makedepends=('cmake' 'ninja' 'vtk' 'hdf5')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "hekate-$_hekate_tag.tar.gz::https://github.com/flajann2/hekate/archive/refs/tags/$_hekate_tag.tar.gz")
sha256sums=('9d9240252c596ca9b5f35e6100253052a66d0919c1ab3be1ea45302da773c76e'
            'b3b121789e36cd662f93b689c50545d6668ab55fb0bc65280e9d1a26f070e3a9')

prepare() {
  rm -rf "$pkgname-cpp-$pkgver/third_party/hekate"
  mkdir -p "$pkgname-cpp-$pkgver/third_party"
  # GitHub names the folder without the tag's "v": hekate-0.1.1
  mv "hekate-${_hekate_tag#v}" "$pkgname-cpp-$pkgver/third_party/hekate"
}

build() {
  cmake --fresh -B build -S "$pkgname-cpp-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DENABLE_PLAYGROUND=OFF \
    -DSLITSCAN_REGENERATE_UI=OFF 
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-cpp-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
