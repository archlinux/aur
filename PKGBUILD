# Maintainer: Craig <fast dot code dot studio at gmail dot com>

pkgname=thermal-camera-redux-git
provides=('thermal-camera-redux')
pkgver=0.9.3.r87
pkgrel=1
pkgdesc="Topdon TC001 (and clone) thermal camera app to read and display live and offline thermal data"
arch=('aarch64' 'x86_64')
url="https://github.com/92es/Thermal-Camera-Redux"
license=('Apache-2.0')
depends=('opencv' 'qt6-base' 'vtk' 'hdf5')
#makedepends=('gtk-doc')
options=('!debug')
source=('git+https://github.com/92es/Thermal-Camera-Redux.git')
sha512sums=('SKIP')
_repodir="Thermal-Camera-Redux"

# Generate a version number based on the number of commits to the default branch.
pkgver() {
  cd $_repodir
  printf "0.9.3.r%s" "$(git rev-list --count HEAD)"
}

prepare() {
  cd $_repodir

  # Update to use OpenCV5 (Git version currently is written for OpenCV4).
  sed -i 's/opencv4/opencv5/g' src/build_redux

  # Fix issue where the color scale UI is not an even width (OpenCV5 seems to require this to be even).
  sed -i 's|ColorScaleWidth = 5 + MyScale;  // 5 to N|ColorScaleWidth = 6 + (MyScale / 2 * 2);  // keep scale width even to prevent crashes in OpenCV 5|' src/tc001.cpp

  # Mark the build script as executable so we can run it below.
  chmod +x src/build_redux
}

build() {
  cd $_repodir/src

  # Run the custom build script for this app.
  ./build_redux
}

package() {
  cd $_repodir
  
  # Copy binary to the package directory.
  install -Dm 755 src/redux -t "${pkgdir}/usr/bin/"
}
