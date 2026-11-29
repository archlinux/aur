# Maintainer: Smoolak <smoolak@gmail.com>
pkgname=obs-studio-plugin-browser-nvidia
pkgver=33.0.3
pkgrel=1
pkgdesc='NVIDIA browser source acceleration for OBS Studio via the obs-nvidia launcher'
arch=('x86_64')
url='https://github.com/obsproject/obs-browser'
license=('GPL-2.0-only')
depends=("obs-studio=$pkgver" 'bubblewrap' 'cef=156.0.30' 'glibc' 'libgcc'
         'libstdc++' 'libx11' 'qt6-base')
makedepends=('cmake' 'libdrm' 'mesa' 'nlohmann-json' 'pkgconf' 'simde')
conflicts=('obs-studio-nvidia-browser')
install=obs-studio-plugin-browser-nvidia.install
_commit=08a0ada1d77b7003735823ff07cf1be1fb427ac1
source=("obs-browser-$_commit.tar.gz::https://codeload.github.com/obsproject/obs-browser/tar.gz/$_commit"
        'CMakeLists.txt' 'obs-nvidia' 'obs-browser-nvidia-gpu-rendering.patch')
sha256sums=('ac2c3e322467827245f54dd99098031b1ea12898511c8c8162e42f6e46c2a2f1'
            '09b4ef6077eb477105573423875fcd5b07903f4f113c29d5e48172196b5619f8'
            '9024c47f5810cca795fd5058fea66daad3161bab7289377107b452a8d6eb09f6'
            'd120b6a9b42a89170f6c784f03725f7f0565892de3b3087c3b164f7436123795')

prepare() {
  ln -sfnT "obs-browser-$_commit" browser
  patch --fuzz=0 -d browser -Np1 -i "$srcdir/obs-browser-nvidia-gpu-rendering.patch"
  # The standalone CMake project provides Libdrm::Libdrm through pkg-config.
  sed -i '/^find_package(Libdrm REQUIRED)$/d' browser/cmake/os-linux.cmake
  sed -i 's|INSTALL_RPATH ".*"|INSTALL_RPATH "/usr/lib/cef/"|' browser/cmake/os-linux.cmake
}

build() {
  local cef_api
  cef_api=$(sed -nE 's/^#define CEF_API_VERSION_LAST CEF_API_VERSION_([0-9]+)$/\1/p' /usr/include/cef/include/cef_api_versions.h)
  test -n "$cef_api"
  cmake -S "$srcdir" -B build -DCMAKE_INSTALL_PREFIX=/usr -DCEF_API_VERSION="$cef_api"
  cmake --build build
}

check() {
  sh -n "$srcdir/obs-nvidia"
  test -s build/browser/obs-browser.so
  test -x build/browser/obs-browser-page
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm755 "$srcdir/obs-nvidia" "$pkgdir/usr/bin/obs-nvidia"
}
