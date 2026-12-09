# Maintainer: Alen <keri.alen@gmail.com>

pkgname=audiowave
pkgver=0.4.1
pkgrel=1
pkgdesc="Modular desktop audio player inspired by Winamp and AIMP, with tabbed playlists and internet radio"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/AudioWave"
license=('MIT')
provides=('audiowave-next')
conflicts=('audiowave-next')
replaces=('audiowave-next')
depends=('gcc-libs' 'glibc' 'qt6-base' 'qt6-svg' 'ffmpeg' 'taglib' 'sqlite' 'libxcb' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja')
checkdepends=('catch2' 'dbus' 'glib2')
optdepends=('pipewire-pulse: sound output through PipeWire (any PulseAudio, ALSA or JACK setup also works)'
            'dunst: desktop notifications on window managers without a notification service')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# For a new tag: `updpkgsums && makepkg --printsrcinfo > .SRCINFO`
sha256sums=('647f4bbb53f13d51a3cd38646a6dfa9f8096fa48cdf4a0371049af55afda544c')

_dir() { echo "$srcdir"/[Aa]udio[Ww]ave-"$pkgver"; }   # GitHub names it AudioWave-<version>

build() {
  # CMAKE_BUILD_TYPE=None keeps makepkg's CFLAGS/CXXFLAGS/LDFLAGS; tests are built, not installed
  cmake -S "$(_dir)" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DAUDIOWAVE_BUILD_TESTS=ON
  cmake --build build
}

check() {
  # no display and no sound card needed; the D-Bus tests start their own bus
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure -j"$(nproc)"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$(_dir)/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
