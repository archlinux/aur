# Maintainer: prietus <prietus at live dot com>
#
# Based on the PKGBUILD of mpd in Arch Linux's [extra], by David Runge,
# Levente Polyak, T.J. Townsend and others.

pkgname=mpd-streaming-git
_branch=master
pkgver=0.26.r20939.g34521a1
pkgrel=1
pkgdesc="Music Player Daemon with Tidal and Qobuz: plays from them and shows their libraries to any MPD client"
arch=(x86_64 aarch64)
url="https://github.com/prietus/mpd-streaming"
license=(
  BSD-2-Clause
  GPL-2.0-or-later
  ISC
  LGPL-2.1-only
)
depends=(
  glibc
  hicolor-icon-theme
  libcdio
  libcdio-paranoia
  libgcc
  libgme
  libmad
  libmodplug
  libmpcdec
  libnfs
  libshout
  libsidplayfp
  libsoxr
  libstdc++
  pcre2
  python  # for mpd-qobuz-login
  python-tidalapi  # for mpd-tidal-login
  wavpack
  wildmidi
  zlib
  zziplib
)
makedepends=(
  alsa-lib
  avahi
  bzip2
  chromaprint
  curl
  dbus
  expat
  faad2
  ffmpeg
  flac
  fluidsynth
  fmt
  git
  icu
  jack
  lame
  libao
  libid3tag
  libmikmod
  libmpdclient
  libogg
  libopenmpt
  libpulse
  libsamplerate
  libsndfile
  libupnp
  libvorbis
  meson
  mpg123
  nlohmann-json
  openal
  opus
  libpipewire
  python-sphinx
  python-sphinx_rtd_theme
  sqlite
  systemd
  twolame
)
checkdepends=(gtest)
provides=("mpd=${pkgver%%.r*}")
conflicts=(mpd mpd-tidal-git)
backup=(etc/mpd.conf)
install=$pkgname.install
source=(
  "$pkgname::git+$url.git#branch=$_branch"
  mpd.conf
  mpd.sysusers
  mpd.tmpfiles
  mpd.service.override
)
sha256sums=('SKIP'
            'f40f68205834ca53cea3372e930bfe6c2f9ecc9df3b1605df2fec63a658b2e03'
            '676de72238f6d5564f6422cb311a20960486bdbe3d1e9e16e1a6d12af406c0c4'
            '2faa85c12449a5b3ca422ff1c1fa06d057c7e262a74bfa6298c914a92d6f2e7a'
            '311980700d9038dac4d535c21d4e95884ceead9c2d14623d4a9b218f1634a002')

pkgver() {
  cd $pkgname
  # the fork has no tags: the version of meson.build, the number of
  # commits and the commit
  printf '%s.r%s.g%s' \
    "$(sed -n "s/^ *version: *'\([^']*\)'.*/\1/p" meson.build | head -n 1 | tr -- '-~' '..')" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

build() {
  local _meson_options=(
    -D tidal=enabled
    -D qobuz=enabled
    -D documentation=enabled
    -D adplug=disabled
    -D audiofile=disabled
    -D io_uring=disabled  # liburing support broken: https://github.com/MusicPlayerDaemon/MPD/issues/2241
    -D psgplay=disabled
    -D sndio=disabled
    -D shine=disabled
    -D tinyalsa=disabled
    -D tremor=disabled
    -D vgmstream=disabled
    -D b_ndebug=true
    -D test=true
  )

  arch-meson $pkgname build "${_meson_options[@]}"
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  depends+=(
    alsa-lib libasound.so
    avahi libavahi-{client,common}.so
    bzip2 libbz2.so
    chromaprint libchromaprint.so
    curl libcurl.so
    dbus libdbus-1.so
    expat libexpat.so
    faad2 libfaad.so
    ffmpeg libav{codec,filter,format,util}.so
    flac libFLAC.so
    fluidsynth libfluidsynth.so
    fmt libfmt.so
    icu libicui18n.so libicuuc.so
    jack libjack.so
    lame libmp3lame.so
    libao libao.so
    libid3tag libid3tag.so
    libmikmod libmikmod.so
    libmpdclient libmpdclient.so
    libogg libogg.so
    libopenmpt libopenmpt.so
    libpipewire libpipewire-0.3.so
    libpulse libpulse.so
    libsamplerate libsamplerate.so
    libsndfile libsndfile.so
    libupnp libixml.so libupnp.so
    libvorbis libvorbis{,enc}.so
    mpg123 libmpg123.so
    openal libopenal.so
    opus libopus.so
    sqlite libsqlite3.so
    systemd-libs libsystemd.so
    twolame libtwolame.so
  )

  meson install -C build --destdir "$pkgdir"
  install -vDm 644 $pkgname/doc/mpdconf.example -t "$pkgdir/usr/share/doc/mpd/"
  install -vDm 644 $pkgname/LICENSES/*.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -vDm 644 mpd.service.override "$pkgdir/usr/lib/systemd/system/mpd.service.d/00-arch.conf"
  install -vDm 644 mpd.conf -t "$pkgdir/etc/"
  install -vDm 644 mpd.sysusers "$pkgdir/usr/lib/sysusers.d/mpd.conf"
  install -vDm 644 mpd.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/mpd.conf"

  # Tidal: the script which logs in, the guide and the examples
  install -vDm 755 $pkgname/contrib/tidal-login.py "$pkgdir/usr/bin/mpd-tidal-login"
  install -vDm 644 $pkgname/contrib/tidal/{README.md,mpd.conf,ncmpcpp.conf} -t "$pkgdir/usr/share/doc/mpd/tidal/"

  # Qobuz: likewise
  install -vDm 755 $pkgname/contrib/qobuz-login.py "$pkgdir/usr/bin/mpd-qobuz-login"
  install -vDm 644 $pkgname/contrib/qobuz/{README.md,mpd.conf} -t "$pkgdir/usr/share/doc/mpd/qobuz/"
}

# vim:set sw=2 sts-=1 et:
