# Maintainer: Gijs Vermeulen <gijsvrm at gmail dot com>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: carstene1ns <arch.carsten@teibes.de>
# Contributor: Giuseppe Calà  <jiveaxe@gmail.com>
# Contributor: Ray Rashif <schiv@archlinux.org>
# Contributor: damir <damir@archlinux.org>

pkgname=lib32-fluidsynth
_name=${pkgname#lib32-}
pkgver=2.6.4
pkgrel=2
pkgdesc="A real-time software synthesizer based on the SoundFont 2 specifications (32-bit)"
arch=(x86_64)
url="https://www.fluidsynth.org/"
_url="https://github.com/fluidsynth/fluidsynth"
license=(LGPL-2.1-or-later)
depends=(
  "fluidsynth>=$pkgver"
  lib32-gcc-libs
  lib32-glibc
  lib32-sdl3
)
makedepends=(
  cmake
  lib32-alsa-lib
  lib32-dbus
  lib32-jack
  lib32-ladspa
  lib32-libpipewire
  lib32-libpulse
  lib32-libsndfile
  lib32-portaudio
  lib32-readline
  lib32-systemd
)
# soundfont-synthesizer is the program, which is not shipped here
provides=(
  libfluidsynth.so
)
source=(
  $_name-$pkgver.tar.gz::$_url/archive/v$pkgver.tar.gz
)
sha512sums=('7e29c33ab09b388ab6f2e0180fe77f13b6eda7a8105e4a52593d75aad5ec9eff307ed352c39bfe1ffa9d36da55d094d5f59521e12ce6a14f3a4779759f10d917')
b2sums=('4ee1ce1da43d8a63c10e0d64654e6a10b2686c8aec531a4c7eb0b5d905fb3c75fa287b619499ffc1d39405e896976d9305fe689c013de868ad7c04443194c188')

build() {
  local cmake_options=(
    -B build
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_LIBDIR=lib32
    -D CMAKE_INSTALL_PREFIX=/usr
    -D FLUID_DAEMON_ENV_FILE=/etc/conf.d/fluidsynth
    -D LIB_SUFFIX=""
    -D enable-ladspa=ON
    -D enable-portaudio=ON
    -S $_name-$pkgver
    -W no-dev
  )

  export CC='gcc -m32'
  export CXX='g++ -m32'
  export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

  cmake "${cmake_options[@]}"
  cmake --build build --verbose
}

check() {
  make check -k -C build
}

package() {
  # lib32-libpulse and lib32-readline do not provide their sonames
  # lib32-systemd is not linked, but fluidsynth.pc requires it
  depends+=(
    lib32-alsa-lib libasound.so
    lib32-dbus libdbus-1.so
    lib32-jack libjack.so
    lib32-libpipewire libpipewire-0.3.so
    lib32-libpulse
    lib32-libsndfile libsndfile.so
    lib32-portaudio libportaudio.so
    lib32-readline
    lib32-systemd
  )

  DESTDIR="$pkgdir" cmake --install build
  rm -rf "$pkgdir"/usr/{bin,include,share}
}
