# Maintainer: Christopher Arndt <aur -at- chrisarndt -dot- de>

_pkgname=mda-lv2
pkgname=$_pkgname-git
pkgver=1.2.12.r302.fb85abe
pkgrel=1
pkgdesc='A port of the MDA VST plugins to the LV2 format (git version)'
arch=(x86_64)
url='http://drobilla.net/software/mda-lv2.html'
license=(0BSD GPL-2.0-or-later MIT)
groups=(lv2-plugins pro-audio)
depends=(glibc libgcc libstdc++)
makedepends=(git lv2 meson python)
checkdepends=(lv2lint)
provides=($_pkgname "${_pkgname//-/.}")
conflicts=($_pkgname $_pkgname-svn "${_pkgname//-/.}")
source=("$_pkgname::git+https://gitlab.com/drobilla/mda-lv2.git")
sha256sums=('SKIP')
_plugin_uri="http://drobilla.net/plugins/mda/"

pkgver() {
  cd $_pkgname
  local ver=$(grep -E "^\s+version: '[0-9]+\.[0-9]+\.[0-9]+'" meson.build | cut -d "'" -f 2)
  echo $ver.r$(git rev-list --count HEAD).$(git rev-parse --short HEAD)
}

build() {
  arch-meson --reconfigure -D tests=disabled $_pkgname $_pkgname-build
  meson compile -C $_pkgname-build
}

check() {
  local _plugin
  local plugins=(Ambience Bandisto BeatBox Combo DX10 DeEss Degrade Delay Detune
    Dither DubDelay Dynamics EPiano Image JX10 Leslie Limiter Loudness MultiBand
    Overdrive Piano RePsycho RezFilter RingMod RoundPan Shepard Splitter Stereo
    SubSynth TalkBox TestTone ThruZero Tracker Transient VocInput Vocoder)
  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker)

  cd $_pkgname-build
  mkdir -p .lv2
  ln -vsf "$PWD"/mda.lv2 .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  for plugin in "${plugins[@]}"; do
    # NOTE: whitelist globally visible library: https://gitlab.com/drobilla/mda-lv2/-/issues/2
    LV2_PATH="$PWD"/.lv2 lv2lint -M pack -s lvz_new_audioeffectx "$_plugin_uri$plugin"
  done

  # upstream tests require 'autoship', which is not packaged nor vendored in the project
  #meson test -C $_pkgname-build
}

package() {
  meson install -C $_pkgname-build --destdir "$pkgdir"
  install -vDm 644 $_pkgname/{NEWS,README.md} -t "$pkgdir"/usr/share/doc/$pkgname
  install -vDm 644 $_pkgname/LICENSES/* -t "$pkgdir"/usr/share/licenses/$pkgname
}

# vim:set ts=2 sw=2 et:

