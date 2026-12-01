# Maintainer: LogicalKarma
# pipewire-smooth-patch: meant to hold TEMPORARY fixes for PipeWire audio artifacts until they are
# upstream. It builds the LATEST PipeWire release (or the one in _pin) with the patches on top;
# patches already contained in that release are skipped automatically. If a new release breaks a
# patch, the build stops - pin the last working release in _pin or stop updating; that is up to you.
# Packaging derived from Arch Linux's pipewire PKGBUILD (1:1.6.12-1).
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Jan Alexander Steffens (heftig) <heftig@archlinux.org>
# Contributor: Jan de Groot <jgc@archlinux.org>

pkgbase=pipewire-smooth-patch-git
pkgname=(
  pipewire-smooth-patch-git
  alsa-card-profiles-smooth-patch-git
  gst-plugin-pipewire-smooth-patch-git
  libpipewire-smooth-patch-git
  pipewire-alsa-smooth-patch-git
  pipewire-audio-smooth-patch-git
  pipewire-docs-smooth-patch-git
  pipewire-ffado-smooth-patch-git
  pipewire-jack-smooth-patch-git
  pipewire-jack-client-smooth-patch-git
  pipewire-libcamera-smooth-patch-git
  pipewire-netjack2-smooth-patch-git
  pipewire-onnx-smooth-patch-git
  pipewire-pulse-smooth-patch-git
  pipewire-roc-smooth-patch-git
  pipewire-system-services-smooth-patch-git
  pipewire-v4l2-smooth-patch-git
  pipewire-x11-bell-smooth-patch-git
  pipewire-zeroconf-smooth-patch-git
)
pkgver=1.6.12
pkgrel=1
epoch=1
pkgdesc="Low-latency audio/video router and processor - smooth patch: latest release with temporary fixes for audio artifacts (lost audio/clicks on pause, cut-off stream ends, xruns when streams start/stop) until they land upstream"
url="https://pipewire.org"
arch=(x86_64)
license=(MIT)
makedepends=(
  alsa-lib
  avahi
  bluez-libs
  dbus
  dconf
  doxygen
  fftw
  git
  glib2
  glib2-devel
  graphviz
  gst-plugins-base
  jack2
  libcamera
  libcanberra
  libebur128
  libfdk-aac
  libffado
  libfreeaptx
  libgcc
  liblc3
  libldac
  libmysofa
  libpulse
  libsndfile
  libstdc++
  libusb
  libx11
  libxfixes
  lilv
  meson
  ncurses
  onnxruntime
  opus
  python-docutils
  readline
  roc-toolkit
  rtkit
  sbc
  sdl2
  spandsp
  systemd
  valgrind
  webrtc-audio-processing-1
)
checkdepends=(
  desktop-file-utils
  openal
)
source=(
  "git+https://gitlab.freedesktop.org/pipewire/pipewire.git"
  pipewire-sysusers.conf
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
        'ea19c2cd60b7b9773b48b2a044c764fbec260ec356d4a0f66a31737015dad5f1509145bf97094988fc2ea55282e98d52df4448a80e46b9e3c2fef57345b87846'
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
    -D bluez5-codec-lc3plus=disabled
    -D bluez5-codec-ldac-dec=disabled
    -D docs=enabled
    -D jack-devel=true
    -D libjack-path=/usr/lib
    -D man=enabled
    -D rlimits-install=false
    -D selinux=disabled
    -D session-managers=[]
    -D snap=disabled
    -D systemd-system-service=enabled
    -D udevrulesdir=/usr/lib/udev/rules.d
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

package_pipewire-smooth-patch-git() {
  provides=("pipewire=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire)
  license+=(
    # libspa-alsa
    LGPL-2.1-or-later
  )
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    dbus libdbus-1.so
    glibc
    libgcc
    ncurses libncursesw.so
    readline libreadline.so
  )
  optdepends=(
    'gst-plugin-pipewire: GStreamer plugin'
    'pipewire-alsa: ALSA configuration'
    'pipewire-audio: Audio support'
    'pipewire-docs: Documentation'
    'pipewire-ffado: FireWire support'
    'pipewire-jack-client: PipeWire as JACK client'
    'pipewire-jack: JACK replacement'
    'pipewire-libcamera: Libcamera support'
    'pipewire-netjack2: netJACK2 support'
    'pipewire-onnx: ONNX filter support'
    'pipewire-pulse: PulseAudio replacement'
    'pipewire-roc: ROC streaming'
    'pipewire-session-manager: Session manager'
    'pipewire-system-services: System daemon (not recommended)'
    'pipewire-v4l2: V4L2 interceptor'
    'pipewire-x11-bell: X11 bell'
    'pipewire-zeroconf: Zeroconf support'
    'realtime-privileges: realtime privileges with rt module'
    'rtkit: realtime privileges with rtkit module'
  )
  install=pipewire.install

  meson install -C build --destdir "$pkgdir"

  (
    cd "$pkgdir"

    _pick acp usr/lib/udev
    _pick acp usr/share/alsa-card-profile

    _pick gst usr/lib/gstreamer-1.0

    _pick onnx usr/lib/$_spaname/filter-graph/libspa-filter-graph-plugin-onnx.so

    _pick audio usr/bin/pipewire-aes67
    _pick audio usr/bin/pw-{cat,loopback,mididump,midi2play,midi2record,sysex}
    _pick audio usr/bin/pw-{dsd,enc,midi,}play
    _pick audio usr/bin/pw-{midi,}record
    _pick audio usr/bin/spa-{acp-tool,resample}
    _pick audio usr/lib/$_pwname/libpipewire-module-rtp-{sap,sink,source}.so
    _pick audio usr/lib/$_spaname/aec/libspa-aec-webrtc.so
    _pick audio usr/lib/$_spaname/{alsa,bluez5,filter-graph}
    _pick audio usr/lib/alsa-lib
    _pick audio usr/share/$_spaname/bluez5
    _pick audio usr/share/alsa
    _pick audio usr/share/man/man1/pw-{cat,loopback,mididump}.1
    _pick audio usr/share/man/man1/spa-{acp-tool,resample}.1
    _pick audio usr/share/man/man7/libpipewire-module-rtp-{sap,sink,source}.7
    _pick audio usr/share/pipewire/pipewire-aes67.conf

    _pick docs usr/share/doc

    _pick ffado usr/lib/$_pwname/libpipewire-module-ffado*.so
    _pick ffado usr/share/man/man7/libpipewire-module-ffado-driver.7

    _pick jack-client usr/lib/$_pwname/libpipewire-module-jack{-tunnel,dbus-detect}.so
    _pick jack-client usr/lib/$_spaname/jack
    _pick jack-client usr/share/man/man7/libpipewire-module-jack{-tunnel,dbus-detect}.7

    _pick jack usr/bin/pw-jack
    _pick jack usr/include/jack
    _pick jack usr/lib/libjack*
    _pick jack usr/lib/pkgconfig/jack*.pc
    _pick jack usr/share/man/man1/pw-jack.1
    _pick jack usr/share/man/man5/pipewire-jack.conf.5
    _pick jack usr/share/pipewire/jack.conf

    _pick libcamera usr/lib/$_spaname/libcamera

    _pick netjack2 usr/lib/$_pwname/libpipewire-module-netjack2*.so
    _pick netjack2 usr/share/man/man7/libpipewire-module-netjack2*.7

    _pick pulse usr/bin/pipewire-pulse
    _pick pulse usr/lib/$_pwname/libpipewire-module-protocol-pulse.so
    _pick pulse usr/lib/$_pwname/libpipewire-module-pulse-tunnel.so
    _pick pulse usr/lib/systemd/user/pipewire-pulse.*
    _pick pulse usr/share/glib-2.0/schemas/org.freedesktop.pulseaudio.gschema.xml
    _pick pulse usr/share/man/man1/pipewire-pulse.1
    _pick pulse usr/share/man/man5/pipewire-pulse.conf.5
    _pick pulse usr/share/man/man7/libpipewire-module-{protocol-pulse,pulse-tunnel}.7
    _pick pulse usr/share/man/man7/pipewire-pulse*.7
    _pick pulse usr/share/pipewire/pipewire-pulse.conf*

    _pick roc usr/lib/$_pwname/libpipewire-module-roc*.so
    _pick roc usr/share/man/man7/libpipewire-module-roc-{sink,source}.7

    _pick v4l2 usr/bin/pw-v4l2 usr/lib/$_pwname/v4l2
    _pick v4l2 usr/share/man/man1/pw-v4l2.1

    _pick x11-bell usr/lib/$_pwname/libpipewire-module-x11-bell.so
    _pick x11-bell usr/share/man/man7/libpipewire-module-x11-bell.7

    _pick zeroconf usr/lib/$_pwname/libpipewire-module-rtp-session.so
    _pick zeroconf usr/lib/$_pwname/libpipewire-module-snapcast-discover.so
    _pick zeroconf usr/lib/$_pwname/libpipewire-module-{raop,zeroconf}-*.so
    _pick zeroconf usr/share/man/man7/libpipewire-module-rtp-session.7
    _pick zeroconf usr/share/man/man7/libpipewire-module-snapcast-discover.7
    _pick zeroconf usr/share/man/man7/libpipewire-module-{raop,zeroconf}-*.7

    _pick system usr/lib/systemd/system

    _pick lib usr/include/{$_pwname,$_spaname}
    _pick lib usr/lib/$_pwname
    _pick lib usr/lib/$_spaname
    _pick lib usr/lib/lib$_pwname.so*
    _pick lib usr/lib/pkgconfig/lib{$_pwname,$_spaname}.pc
    _pick lib usr/share/man/man7/libpipewire*

    # directories for overrides
    mkdir -p etc/pipewire/{filter-chain,minimal,pipewire,pipewire-avb}.conf.d
  )

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_alsa-card-profiles-smooth-patch-git() {
  provides=("alsa-card-profiles=$epoch:$pkgver-$pkgrel")
  conflicts=(alsa-card-profiles)
  pkgdesc+=" - ALSA card profiles"
  license=(LGPL-2.1-or-later)

  mv acp/* "$pkgdir"
}

package_gst-plugin-pipewire-smooth-patch-git() {
  provides=("gst-plugin-pipewire=$epoch:$pkgver-$pkgrel")
  conflicts=(gst-plugin-pipewire)
  pkgdesc="Multimedia graph framework - pipewire plugin"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glib2 libg{lib,object}-2.0.so
    glibc
    gst-plugins-base-libs
    gstreamer
    libgcc
    pipewire-session-manager
  )

  mv gst/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_libpipewire-smooth-patch-git() {
  provides=("libpipewire=$epoch:$pkgver-$pkgrel")
  conflicts=(libpipewire)
  pkgdesc+=" - client library"
  depends=(
    dbus libdbus-1.so
    glib2 libglib-2.0.so
    glibc
    libgcc
    systemd-libs libsystemd.so libudev.so
  )
  provides+=(lib$_pwname.so)

  mv lib/* "$pkgdir"

  # directories for overrides
  mkdir -p "$pkgdir"/etc/pipewire/client{,-rt}.conf.d

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-alsa-smooth-patch-git() {
  provides=("pipewire-alsa=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-alsa)
  pkgdesc+=" - ALSA configuration"
  depends=(
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    pipewire-session-manager
  )

  mkdir -p "$pkgdir/etc/alsa/conf.d"
  ln -st "$pkgdir/etc/alsa/conf.d" \
    /usr/share/alsa/alsa.conf.d/99-pipewire-default.conf

  install -Dm644 /dev/null \
    "$pkgdir/usr/share/pipewire/media-session.d/with-alsa"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-audio-smooth-patch-git() {
  provides=("pipewire-audio=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-audio)
  pkgdesc+=" - Audio support"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire=$epoch:$pkgver-$pkgrel"
    alsa-card-profiles
    alsa-lib libasound.so
    bluez-libs libbluetooth.so
    dbus libdbus-1.so
    fftw libfftw3f.so
    glib2 libg{lib,object,io}-2.0.so
    glibc
    libebur128
    libfdk-aac libfdk-aac.so
    libfreeaptx libfreeaptx.so
    libgcc
    liblc3 liblc3.so
    libldac libldacBT_enc.so
    libmysofa libmysofa.so
    libsndfile libsndfile.so
    libstdc++
    libusb libusb-1.0.so
    lilv liblilv-0.so
    opus libopus.so
    sbc libsbc.so
    spandsp libspandsp.so
    systemd-libs
    webrtc-audio-processing-1 libwebrtc-audio-processing-1.so
  )
  provides+=(
    ladspa-host
    lv2-host
  )

  mv audio/* "$pkgdir"

  # directory for overrides
  mkdir -p "$pkgdir/etc/pipewire/pipewire-aes67.conf.d"

  mkdir -p "$pkgdir/etc/alsa/conf.d"
  ln -st "$pkgdir/etc/alsa/conf.d" \
    /usr/share/alsa/alsa.conf.d/50-pipewire.conf

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-docs-smooth-patch-git() {
  provides=("pipewire-docs=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-docs)
  pkgdesc+=" - documentation"

  mv docs/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-ffado-smooth-patch-git() {
  provides=("pipewire-ffado=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-ffado)
  pkgdesc+=" - FireWire support"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    libffado libffado.so
  )

  mv ffado/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-jack-smooth-patch-git() {
  provides=("pipewire-jack=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-jack)
  pkgdesc+=" - JACK replacement"
  license+=(
    # libjackserver
    GPL-2.0-only
    LGPL-2.1-or-later
  )
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    pipewire-session-manager
    sh
  )
  optdepends=(
    'jack-example-tools: for official JACK example-clients and tools'
  )
  conflicts+=(
    jack
    jack2
    pipewire-jack-client pipewire-jack-client-smooth-patch-git
  )
  provides+=(
    jack
    libjack.so
    libjacknet.so
    libjackserver.so
  )

  mv jack/* "$pkgdir"

  # directory for overrides
  mkdir -p "$pkgdir/etc/pipewire/jack.conf.d"

  install -Dm644 /dev/null \
    "$pkgdir/usr/share/pipewire/media-session.d/with-jack"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-jack-client-smooth-patch-git() {
  provides=("pipewire-jack-client=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-jack-client)
  pkgdesc+=" - PipeWire as JACK client"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    dbus libdbus-1.so
    glibc
    jack libjack.so
    libgcc
  )
  conflicts+=(pipewire-jack pipewire-jack-smooth-patch-git)

  mv jack-client/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-libcamera-smooth-patch-git() {
  provides=("pipewire-libcamera=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-libcamera)
  pkgdesc+=" - Libcamera support"
  depends=(
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    libcamera libcamera-base.so libcamera.so
    libgcc
    libstdc++
  )

  mv libcamera/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-netjack2-smooth-patch-git() {
  provides=("pipewire-netjack2=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-netjack2)
  pkgdesc+=" - netJACK2 support"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    opus libopus.so
  )

  mv netjack2/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-onnx-smooth-patch-git() {
  provides=("pipewire-onnx=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-onnx)
  pkgdesc+=" - ONNX filter support"
  depends=(
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    onnxruntime
  )

  mv onnx/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-pulse-smooth-patch-git() {
  provides=("pipewire-pulse=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-pulse)
  pkgdesc+=" - PulseAudio replacement"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    avahi libavahi-{client,common}.so
    dbus libdbus-1.so
    dconf
    glib2 libg{lib,object,io}-2.0.so
    glibc
    libgcc
    libpulse libpulse.so
    pipewire-session-manager
  )
  provides+=(pulse-native-provider)
  conflicts+=(pulseaudio)
  install=pipewire-pulse.install

  mv pulse/* "$pkgdir"

  # directory for overrides
  mkdir -p "$pkgdir/etc/pipewire/pipewire-pulse.conf.d"

  install -Dm644 /dev/null \
    "$pkgdir/usr/share/pipewire/media-session.d/with-pulseaudio"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-roc-smooth-patch-git() {
  provides=("pipewire-roc=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-roc)
  pkgdesc+=" - ROC streaming support"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    libgcc
    roc-toolkit libroc.so
  )

  mv roc/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-system-services-smooth-patch-git() {
  provides=("pipewire-system-services=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-system-services)
  pkgdesc+=" - System services"
  depends=(
    "pipewire-pulse=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
  )

  mv system/* "$pkgdir"

  install -Dm644 pipewire-sysusers.conf \
    "$pkgdir/usr/lib/sysusers.d/pipewire.conf"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-v4l2-smooth-patch-git() {
  provides=("pipewire-v4l2=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-v4l2)
  pkgdesc+=" - V4L2 interceptor"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    pipewire-session-manager
    sh
  )

  mv v4l2/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-x11-bell-smooth-patch-git() {
  provides=("pipewire-x11-bell=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-x11-bell)
  pkgdesc+=" - X11 bell"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    glibc
    libcanberra libcanberra.so
    libx11
    libxfixes
  )

  mv x11-bell/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_pipewire-zeroconf-smooth-patch-git() {
  provides=("pipewire-zeroconf=$epoch:$pkgver-$pkgrel")
  conflicts=(pipewire-zeroconf)
  pkgdesc+=" - Zeroconf support"
  depends=(
    "libpipewire=$epoch:$pkgver-$pkgrel" lib$_pwname.so
    "pipewire-audio=$epoch:$pkgver-$pkgrel"
    "pipewire=$epoch:$pkgver-$pkgrel"
    avahi libavahi-{client,common}.so
    glibc
    libgcc
    openssl libcrypto.so
    opus libopus.so
  )

  mv zeroconf/* "$pkgdir"

  install -Dm644 pipewire/COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim:set sw=2 sts=-1 et:
