# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <aur -at- chrisarndt -dot de>
# Contributor: Sam Mulvey <archlinux at sammulvey.com>
# Contributor: Andrea Scarpino <andrea@archlinux.org>
# Contributor: Ganjolinux aka Basalari David <ganjolinux@gmail.com>
# Contributor: speps <speps at aur dot archlinux dot org>
# Contributor: B3l3tte <ouack23 at yahoo.fr>

pkgname=darkice
pkgver=1.8
pkgrel=1
pkgdesc='Reads live audio from backends, encodes it and streams it to a server'
arch=(aarch64 armv6h armv7h x86_64)
url='http://www.darkice.org/'
license=(GPL-3.0-or-later)
depends=(alsa-lib faac flac glibc jack lame libfdk-aac libgcc libpulse libsamplerate libstdc++
         libvorbis openssl opus twolame)
checkdepends=(python)
source=("$pkgname-$pkgver.tar.gz::https://github.com/rafael2k/$pkgname/archive/refs/tags/v$pkgver.tar.gz"
        'darkice@.service')
sha256sums=('e6fbe6580959bc68832642a1c5bf953135ec5b05ccea654ea9d7ff91c8d1b609'
            '7c65f92c885ed7e141d3289fd8e108dc3d7c19d5c4b3f948e7ce3ad6c653cd12')

build() {
  cd $pkgname-$pkgver/darkice
  export CXXFLAGS="$CXXFLAGS -std=c++11"
  ./autogen.sh \
    --prefix=/usr \
    --sysconfdir=/etc \
    --with-alsa \
    --with-faac \
    --with-flac \
    --with-faac \
    --with-fdkaac \
    --with-fdk-xhe-aac \
    --with-jack \
    --with-lame \
    --with-openssl \
    --with-opus \
    --with-twolame \
    --with-pulseaudio \
    --with-samplerate \
    --with-vorbis
  make
}

check() {
  cd $pkgname-$pkgver/darkice
  export CXXFLAGS="$CXXFLAGS -std=c++11"
  make check
}

package() {
  depends+=(libasound.so libcrypto.so libfaac.so libfdk-aac.so libFLAC.so libgcc_s.so
            libjack.so libmp3lame.so libogg.so libopus.so libpulse-simple.so libpulse.so
            libsamplerate.so libssl.so libstdc++.so libtwolame.so libvorbis.so libvorbisenc.so)
  cd $pkgname-$pkgver/darkice
  make DESTDIR="$pkgdir" install
  # systemd service
  install -Dm644 "$srcdir"/darkice@.service -t "$pkgdir"/usr/lib/systemd/user
}
