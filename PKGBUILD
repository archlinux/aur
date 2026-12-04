# Maintainer: Huy Cuong Nguyen <huycn@users.noreply.github.com>

pkgname=s3-file-manager-git
_name=s3-file-manager
pkgver=1.0.0.r0.g62f08bb
pkgrel=1
pkgdesc='Dual-panel file manager for Amazon S3 and S3-compatible storage (Qt 6)'
arch=('x86_64' 'aarch64')
url='https://github.com/huycn/s3-file-manager'
license=('MIT')
depends=('aws-crt-cpp' 'aws-sdk-cpp-core' 'aws-sdk-cpp-s3' 'glibc' 'hicolor-icon-theme'
         'libgcc' 'libstdc++' 'qrencode' 'qt6-base' 'qt6-svg' 'qtkeychain-qt6')
makedepends=('cmake' 'git' 'ninja' 'qt6-tools')
optdepends=('qt6-wayland: native Wayland support'
            'aws-cli-v2: aws sso login for AWS SSO profiles')
provides=("$_name")
conflicts=("$_name")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -B build -S "$_name" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DS3FM_FETCH_QTKEYCHAIN=OFF \
    -DS3FM_UPDATE_CHECK=OFF \
    -Wno-dev
  cmake --build build
}

check() {
  # Integration tests need an S3 server (MinIO); perf tests are benchmarks.
  ctest --test-dir build --output-on-failure -j"$(nproc)" -LE 'integration|perf'
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_name/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
