# SPDX-FileCopyrightText: 2026 [mibli@github]
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: mibli <mibli@gmx.com>
pkgname=obs-mplflow
pkgver=0.2.1
pkgrel=1
pkgdesc='Media playlist source for OBS Studio with automated scene transitions'
arch=('x86_64')
license=('GPL-3.0-or-later')
depends=('obs-studio' 'qt6-base' 'ffmpeg' 'glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'ninja' 'boost')
url='https://github.com/mibli/obs-mplflow'
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Filled from the published archive by prepare-release.sh.
sha256sums=('1f03eb024606ce0d6d03a24614215a4f4577f46a019b50bcd2516eed58579a14')

build() {
  cmake -S "$srcdir/$pkgname-$pkgver" -B "$srcdir/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_DATADIR=share \
    -DBUILD_PREVIEW=OFF \
    -DBUILD_TESTING=ON \
    -DBUILD_METADATA_PROVIDER=ON \
    -DBUILD_JSON_CODEC=ON \
    -DBUILD_OBS_PLUGIN=ON \
    -DBUILD_OBS_QT_EDITOR=ON \
    -DOBS_ACCEPT_UNVERIFIED_ENDS=ON \
    -DMPLFLOW_OBS_LAYOUT=auto
  cmake --build "$srcdir/build"
}

check() {
  ctest --test-dir "$srcdir/build" --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
