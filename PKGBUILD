# Maintainer: Alen <keri.alen@gmail.com>

pkgname=audiowave-git
_pkgname=audiowave
pkgver=0.4.1.r0.g57d89f0
pkgrel=1
pkgdesc="Modular desktop audio player inspired by Winamp and AIMP, with tabbed playlists and internet radio (latest main)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/AudioWave"
license=('MIT')
provides=("audiowave=${pkgver%%.r*}" 'audiowave-next')
conflicts=('audiowave' 'audiowave-next')
depends=('gcc-libs' 'glibc' 'qt6-base' 'qt6-svg' 'ffmpeg' 'taglib' 'sqlite' 'libxcb' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'git')
checkdepends=('catch2' 'dbus' 'glib2')
optdepends=('pipewire-pulse: sound output through PipeWire (any PulseAudio, ALSA or JACK setup also works)'
            'dunst: desktop notifications on window managers without a notification service')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # v0.4.1-12-gabc1234 → 0.4.1.r12.gabc1234; tags v0.4.0 and up (older v0.3.x tags are the Python version)
  git describe --long --tags --abbrev=7 --match 'v0.[4-9]*' --match 'v[1-9]*' 2>/dev/null |
    sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' ||
    printf '%s.r%s.g%s' "$(grep -Po '^project\(audiowave VERSION \K[0-9.]+' CMakeLists.txt)" \
      "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -S "$_pkgname" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DAUDIOWAVE_BUILD_TESTS=ON
  cmake --build build
}

check() {
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure -j"$(nproc)"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
