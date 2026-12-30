# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <aur -at- chrisarndt -dot- de>

_name=Ildaeil
pkgname=${_name,,}
pkgver=1.3
pkgrel=2
pkgdesc='A mini-plugin host working as a plugin or JACK application'
arch=(x86_64 aarch64)
url="https://github.com/DISTRHO/$_name"
license=(GPL-2.0-or-later)
depends=(carla glibc libgcc libstdc++ libx11 libxext libxcursor libxrandr)
makedepends=(dbus flac libglvnd libsndfile)
checkdepends=(lv2lint)
provides=(lv2-host)
groups=(clap-plugins lv2-plugins pro-audio vst-plugins vst3-plugins)
optdepends=(
    'clap-host: for CLAP plugins'
    'jack: for the standalone app'
    'lv2-host: for LV2 plugins'
    'vst-host: for VST2 plugins'
    'vst3-host: for VST3 plugins'
)
source=("https://github.com/DISTRHO/$_name/releases/download/v$pkgver/$_name-src-$pkgver.tar.xz")
sha256sums=('ac28837ddecb49181404054c0c260ec126eedfc835e236d5064da971a486161a')
_plugin_uri="https://distrho.kx.studio/plugins/ildaeil"

build() {
  cd $_name-$pkgver
  make \
    USE_SYSTEM_CARLA_BINS=true \
    SKIP_NATIVE_AUDIO_FALLBACK=true \
    VERBOSE=1
}

check() {
  cd $_name-$pkgver

  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker)

  mkdir -p .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  for typ in FX MIDI Synth; do
    ln -vsf "$PWD"/bin/$_name-$typ.lv2 .lv2
    echo "Checking $_name-$typ.lv2 with lv2lint ..."
    LV2_PATH="$PWD"/.lv2 lv2lint \
      -M pack \
      -s lv2_generate_ttl \
      "$_plugin_uri#${typ,,}"
  done
}

package() {
  depends+=(libdbus-1.so libgcc_s.so libGL.so libmagic.so libsndfile.so libstdc++.so)
  cd $_name-$pkgver
  make PREFIX=/usr DESTDIR="$pkgdir" install
  ln -sf $_name "$pkgdir"/usr/bin/$pkgname
  chmod +x "$pkgdir"/usr/lib/vst/$_name.vst/*.so \
    "$pkgdir"/usr/lib/lv2/$_name-*.lv2/*.so \
    "$pkgdir"/usr/lib/clap/$_name.clap/*.clap
  install -Dm644 README.md -t "$pkgdir"/usr/share/doc/$pkgname
  install -Dm644 screenshots/*.png -t "$pkgdir"/usr/share/doc/$pkgname/screenshots
}
