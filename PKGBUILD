# Maintainer: Joan Bruguera Micó <joanbrugueram@gmail.com>
# Contributor: Eric Bélanger <eric@archlinux.org>

pkgname=moc-tomaszg
pkgver=2.6alpha3.r283.g3dadefe
_commit=3dadefece49692300dafb339f0246f23a4e4b9e0
pkgrel=1
pkgdesc="An ncurses console audio player designed to be powerful and easy to use - upstream fork with experimental features"
arch=('x86_64')
url="https://gitlab.com/tomaszg/mocp"
license=('GPL-2.0-or-later AND GPL-3.0-or-later')
depends=('ncurses' 'popt' 'file' 'libltdl' 'curl' 'dbus'
         'alsa-lib' 'jack' 'libpulse' 'libsamplerate'
         'libmad' 'libid3tag')
makedepends=('git' 'autoconf-archive' 'zlib'
             'faad2' 'ffmpeg' 'flac' 'libmodplug' 'mpg123' 'libmpcdec' 'taglib'
             'opusfile' 'libsndfile' 'libogg' 'speex' 'libvorbis' 'wavpack')
optdepends=('faad2: for using the aac plugin'
            'ffmpeg: for using the ffmpeg plugin'
            'flac: for using the flac plugin'
            'libmodplug: for using the modplug plugin'
            'mpg123: for using the mpg123 plugin'
            'libmpcdec: for using the musepack plugin'
            'taglib: for using the musepack plugin'
            'opusfile: for using the opus plugin'
            'libsndfile: for using the sndfile plugin'
            'libogg: for using the speex plugin'
            'speex: for using the speex plugin'
            'libvorbis: for using the vorbis plugin'
            'wavpack: for using the wavpack plugin'
            'pulse-native-provider: for local PulseAudio playback')
provides=('moc')
conflicts=('moc')
source=("git+https://gitlab.com/tomaszg/mocp.git#commit=${_commit}"
        fix-aac-year.patch)
sha256sums=('0981fd8fe31ecd8092f930e4b29d44439771bbe0416f9b0f9756dda63af3c3b2'
            '803098cb92a32d89d5cad3c4a236df7cd2a14142b2fbb7304335b4252448fd40')

prepare() {
  cd mocp
  patch -p1 -i ../fix-aac-year.patch
  cp /usr/share/gettext/config.rpath .
  autoreconf -fi
}

build() {
  cd mocp
  ./configure --prefix=/usr --without-rcc \
    --with-oss --with-alsa --with-jack --with-aac --with-mp3 \
    --with-musepack --with-vorbis --with-flac --with-wavpack \
    --with-sndfile --with-modplug --with-ffmpeg --with-speex \
    --with-samplerate --with-curl  --disable-cache --disable-debug \
    --with-pulse --with-mpris --with-opus --with-mpg123 \
    --without-sndio --without-sidplay2 --without-timidity
  make
}

package() {
  cd mocp
  make DESTDIR="${pkgdir}" install
  # Headers needed to build external decoder plugins (e.g. moc-fluidsynth-plugin)
  install -Dm644 audio.h common.h compat.h decoder.h fifo_buf.h files.h io.h \
    lists.h log.h options.h playlist.h rbtree.h -t "${pkgdir}/usr/include/moc"
}
