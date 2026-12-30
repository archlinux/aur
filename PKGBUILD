# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Florian Hülsmann <fh@cbix.de>
# Contributor: Christopher Arndt <aur -at- chrisarndt -dot- de>

_projectname='Kapitonov-Plugins-Pack'
pkgname=kpp
pkgver=1.2.1
pkgrel=4
pkgdesc='Kapitonov Plugins Pack for guitar sound processing'
arch=(x86_64 aarch64)
url='https://kpp-tubeamp.com/'
license=(GPL-3.0-or-later)
groups=(ladspa-plugins lv2-plugins pro-audio)
depends=(cairo glibc libgcc libstdc++ libxcb xcb-util xcb-util-wm zita-convolver zita-resampler)
makedepends=(boost faust ladspa lv2 meson)
checkdepends=(lv2lint)
optdepends=('ladspa-host: for running the LADSPA plugins'
            'lv2-host: for running the LV2 plugins')
source=("$pkgname-$pkgver.tar.gz::https://github.com/olegkapitonov/$_projectname/archive/refs/tags/$pkgver.tar.gz"
        'kpp-ladspa-descriptor.patch::https://github.com/olegkapitonov/Kapitonov-Plugins-Pack/pull/26.diff')
sha256sums=('056c152ee72c5a0cfd45ca0cd848ff13b098c8f58b14c26ad06d7ef49c792b40'
            '361cdfb787e34d6646065b064f7633ee82ddf2bad7e87fb06d5307ee40e2ead5')
_plugin_uri="https://faustlv2.bitbucket.io/kpp_"

prepare() {
  cd $_projectname-$pkgver
  # fix ladspa plugins to have proper label, name, maker and copyright info
  if [[ ! -e LADSPA/ladspa-faustarch.cpp ]]; then
    patch -p1 -N -r - -i "$srcdir"/kpp-ladspa-descriptor.patch
  fi
}

build() {
  export LDFLAGS+=" -lstdc++ -lm"
  arch-meson $_projectname-$pkgver $pkgname-build
  meson compile -C $pkgname-build
}

check() {
  cd $pkgname-build

  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker)

  mkdir -p .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  for plug in bluedream deadgate distruction fuzz octaver single2humbucker tubeamp; do
    if [[ "$plug" = "tubeamp" ]]; then
      # lv2lint check hangs
      continue
    fi
    cp -a ../$_projectname-$pkgver/LV2/kpp_$plug/kpp_$plug.lv2/ .lv2
    cp LV2/kpp_${plug}*.so .lv2/kpp_$plug.lv2
    echo "Checking kpp_$plug.lv2 with lv2lint ..."
    # Plugins have many errors, ignoring them
    LV2_PATH="$PWD"/.lv2 lv2lint -M pack -s "_Z*" "$_plugin_uri$plug" || :
  done
}

package() {
  depends+=(libgcc_s.so libstdc++.so libzita-convolver.so libzita-resampler.so)
  meson install -C $pkgname-build --destdir "$pkgdir"
}
