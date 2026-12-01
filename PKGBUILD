# Maintainer: LogicalKarma
# pipewire-smooth-patch: meant to hold TEMPORARY fixes for PipeWire audio artifacts until they are
# upstream. It builds the LATEST PipeWire release (or the one in _pin) with the patches on top;
# patches already contained in that release are skipped automatically. If a new release breaks a
# patch, the build stops - pin the last working release in _pin or stop updating; that is up to you.
# Packaging derived from Arch Linux's lib32-pipewire PKGBUILD (1:1.6.12-1).
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Jan Alexander Steffens (heftig) <heftig@archlinux.org>
# Contributor: Jan de Groot <jgc@archlinux.org>

pkgbase=lib32-pipewire-smooth-patch-git
pkgname=(
  lib32-pipewire-smooth-patch-git
  lib32-libpipewire-smooth-patch-git
  lib32-pipewire-jack-smooth-patch-git
  lib32-pipewire-netjack2-smooth-patch-git
  lib32-pipewire-v4l2-smooth-patch-git
)
pkgver=1.6.12
pkgrel=1
epoch=1
pkgdesc="Low-latency audio/video router and processor - 32-bit - smooth patch: latest release with temporary fixes for audio artifacts (lost audio/clicks on pause, cut-off stream ends, xruns when streams start/stop) until they land upstream"
url="https://pipewire.org"
arch=(x86_64)
license=(MIT)
makedepends=(
  git
  lib32-alsa-lib
  lib32-dbus
  lib32-glib2
  lib32-opus
  lib32-systemd
  meson
  systemd
)
source=(
  "git+https://gitlab.freedesktop.org/pipewire/pipewire.git"
  "smooth-01-async-pause-and-drain.patch"
  "smooth-01b-async-pause-and-drain-1.8.patch"
  "smooth-02-mixer-fade-backport.patch"
  "smooth-03-xrun-diagnostics-stuck-targets.patch"
  "smooth-04-link-destroy-order.patch"
  "smooth-05-no-driver-pending-on-start.patch"
  "smooth-06-warn-xruns.patch"
  "smooth-07-inactive-node-pending.patch"
)
b2sums=('SKIP'
        '5741e808126a457ad044766d8b4d5a9e2f00043ac974c1bdc195cbdff3f892743832d05812f0f0d657039aba8b83f01dd6b10a83a869e4fb9be0d1ebf1164663'
        '6e8d9706d87732168e9c171098686cdf8841a25ff64323a2ddbe44e31622fd202840e8e4477f4710380f9133e27ffb26d780acc965c7a9770cad3bc66a17cdf0'
        '05591aa47aa3959da22ebaa8549e833d7d315b9e748791efbb6a5cdb597a14c3ba07e121e1ada0a901c4a96f7337df4a66c456b2dca9adfbda689f3d8c203003'
        '22d43402064e7a5e21c0ea4dbc3ccb324f7ef3d535ac85f6d35211051d9641ad4ff6de297b4be846dbdd07f1d68d784f79f98b89040d49374bdaf9437dcfe7dc'
        '02c2ee5721ecd6c22ab1870126f67810a1c489c13c6375da70a5a5488904cd440f02807592f5ffea75bf3484297702848ad88529e785e1b7e0c55da85f51cecb'
        'fed20d0ec950bffe737b5ddd1e19c64676dbccf9b91c6fff89a54c9d12ca62d4fb11e26a16688e00428d0ff5d70a09c9caac5baee58985450adcdf15a71e8601'
        '65686f374ff2c97699acde73e3341a464a6ea522c61345cf74e74718394df83b4713d09dbcaab0edfe1c7a216338b67b6812a857776b5d34220deed4d83ed234'
        '675853e4d5c75b3e28c78897a7ff94e34b5466f1d85b37cfb6a9ee5d631b7f3e5c89e148fab32b9dfbd37f822a8474991a5ef9d2fb13929505c3aa8bc584e2a5')

# Release to build: empty = the newest stable PipeWire release (even minor version, e.g. 1.6.x);
# set e.g. _pin=1.6.12 to stay on a release that is known to work.
_pin=
_smooth_patches=(
  'smooth-01-async-pause-and-drain.patch|smooth-01b-async-pause-and-drain-1.8.patch'
  'smooth-02-mixer-fade-backport.patch'
  'smooth-03-xrun-diagnostics-stuck-targets.patch'
  'smooth-04-link-destroy-order.patch'
  'smooth-05-no-driver-pending-on-start.patch'
  'smooth-06-warn-xruns.patch'
  'smooth-07-inactive-node-pending.patch'
)

_latest_release() {
  git tag -l | grep -E '^[0-9]+\.[0-9]*[02468]\.[0-9]+$' | sort -V | tail -1
}

_already_upstream() { # patch file -> 0 if the checked-out release already contains it
  case $1 in
    *mixer-fade-backport*) grep -q SPA_CHUNK_FLAG_FADE spa/include/spa/buffer/buffer.h ;;
    *) local s; s=$(sed -n 's/^Upstream-Subject: //p' "../$1" | head -1)
       [[ -n $s ]] && git log --format=%s HEAD 2>/dev/null | grep -qxF -- "$s" ;;
  esac
}

pkgver() {
  cd pipewire
  git describe --tags --exact-match HEAD
}

prepare() {
  cd pipewire
  local tag=${_pin:-$(_latest_release)} p
  [[ -n $tag ]] || { error "no PipeWire release tag found"; return 1; }
  git checkout -q --force "refs/tags/$tag"
  git clean -qfdx
  msg2 "Building PipeWire $tag"
  local entry alt applied
  for entry in "${_smooth_patches[@]}"; do
    # an entry may list alternatives (a|b): the variant for this release series is used
    p=${entry%%|*}
    if _already_upstream "$p"; then msg2 "$p: already in $tag - skipped"; continue; fi
    applied=
    for alt in ${entry//|/ }; do
      if patch -Np1 --dry-run -s -f -i "../$alt" >/dev/null; then
        patch -Np1 -s -f -i "../$alt"; msg2 "$alt: applied"; applied=1; break
      fi
    done
    if [[ -z $applied ]]; then
      error "${entry//|/ or } does not apply to PipeWire $tag."
      error "This release broke the smooth patch: set _pin to the last release that worked, or stop updating."
      return 1
    fi
  done
}

build() {
  local meson_options=(
    --cross-file lib32
    -D avahi=disabled
    -D avb=disabled
    -D bluez5-codec-lc3=disabled
    -D bluez5-codec-lc3plus=disabled
    -D bluez5-codec-ldac-dec=disabled
    -D bluez5-codec-opus=disabled
    -D bluez5-plc-spandsp=disabled
    -D bluez5=disabled
    -D compress-offload=disabled
    -D docs=disabled
    -D ebur128=disabled
    -D echo-cancel-webrtc=disabled
    -D examples=disabled
    -D fftw=disabled
    -D gstreamer-device-provider=disabled
    -D gstreamer=disabled
    -D jack-devel=true
    -D jack=disabled
    -D libcamera=disabled
    -D libcanberra=disabled
    -D libffado=disabled
    -D libjack-path=/usr/lib32
    -D libmysofa=disabled
    -D libpulse=disabled
    -D libusb=disabled
    -D lv2=disabled
    -D man=disabled
    -D onnxruntime=disabled
    -D pw-cat=disabled
    -D raop=disabled
    -D readline=disabled
    -D rlimits-install=false
    -D roc=disabled
    -D sdl2=disabled
    -D selinux=disabled
    -D session-managers=[]
    -D snap=disabled
    -D sndfile=disabled
    -D systemd-user-service=disabled
    -D tests=disabled
    -D udevrulesdir=/usr/lib/udev/rules.d
    -D v4l2=disabled
    -D x11-xfixes=disabled
    -D x11=disabled
  )

  arch-meson pipewire build "${meson_options[@]}"
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

_pick() {
  local p="$1" f d; shift
  for f; do
    d="$srcdir/$p/${f#$pkgdir/}"
    mkdir -p "$(dirname "$d")"
    mv "$f" "$d"
    rmdir -p --ignore-fail-on-non-empty "$(dirname "$f")"
  done
}

_pwname=pipewire-0.3
_spaname=spa-0.2

package_lib32-pipewire-smooth-patch-git() {
  provides=("lib32-pipewire=$epoch:$pkgver-$pkgrel")
  conflicts=(lib32-pipewire)
  depends=(
    "lib32-libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    lib32-alsa-lib libasound.so
    lib32-gcc-libs
    lib32-glibc
    lib32-opus libopus.so
    lib32-systemd libudev.so
    pipewire
  )
  optdepends=(
    'lib32-pipewire-jack: JACK support'
    'lib32-pipewire-netjack2: netJACK2 support'
    'lib32-pipewire-v4l2: V4L2 interceptor'
  )

  meson install -C build --destdir "$pkgdir"

  (
    cd "$pkgdir"

    _pick audio usr/lib32/$_pwname/libpipewire-module-rtp-{sap,sink,source}.so
    _pick audio usr/lib32/$_spaname/{alsa,filter-graph}

    _pick jack usr/lib32/libjack*
    _pick jack usr/lib32/pkgconfig/jack*.pc

    _pick netjack2 usr/lib32/$_pwname/libpipewire-module-netjack2*.so

    _pick v4l2 usr/lib32/$_pwname/v4l2

    _pick lib usr/lib32/$_pwname
    _pick lib usr/lib32/$_spaname
    _pick lib usr/lib32/lib$_pwname.so*
    _pick lib usr/lib32/pkgconfig/lib{$_pwname,$_spaname}.pc

    rm -r usr/{bin,include,lib,share}
  )

  # Keep audio here
  cp -a audio/* "$pkgdir"
  rm -r audio

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_lib32-libpipewire-smooth-patch-git() {
  provides=("lib32-libpipewire=$epoch:$pkgver-$pkgrel")
  conflicts=(lib32-libpipewire)
  pkgdesc+=" - client library"
  depends=(
    lib32-dbus libdbus-1.so
    lib32-gcc-libs
    lib32-glib2 libglib-2.0.so
    lib32-glibc
    lib32-systemd libsystemd.so
    libpipewire
  )
  provides+=(lib$_pwname.so)

  mv lib/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_lib32-pipewire-jack-smooth-patch-git() {
  provides=("lib32-pipewire-jack=$epoch:$pkgver-$pkgrel")
  conflicts=(lib32-pipewire-jack)
  pkgdesc+=" - JACK support"
  license+=(
    # libjackserver
    GPL-2.0-only
    LGPL-2.1-or-later
  )
  depends=(
    "lib32-libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "lib32-pipewire=$epoch:$pkgver-$pkgrel"
    lib32-glibc
    pipewire-jack
  )
  conflicts+=(
    lib32-jack
    lib32-jack2
  )
  provides+=(
    lib32-jack
    libjack.so
    libjacknet.so
    libjackserver.so
  )

  mv jack/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_lib32-pipewire-netjack2-smooth-patch-git() {
  provides=("lib32-pipewire-netjack2=$epoch:$pkgver-$pkgrel")
  conflicts=(lib32-pipewire-netjack2)
  pkgdesc+=" - netJACK2 support"
  depends=(
    "lib32-libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "lib32-pipewire=$epoch:$pkgver-$pkgrel"
    lib32-glibc
    lib32-opus libopus.so
  )

  mv netjack2/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_lib32-pipewire-v4l2-smooth-patch-git() {
  provides=("lib32-pipewire-v4l2=$epoch:$pkgver-$pkgrel")
  conflicts=(lib32-pipewire-v4l2)
  pkgdesc+=" - V4L2 interceptor"
  depends=(
    "lib32-libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "lib32-pipewire=$epoch:$pkgver-$pkgrel"
    lib$_pwname.so
    lib32-glibc
    pipewire-v4l2
  )

  mv v4l2/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim:set sw=2 sts=-1 et:
