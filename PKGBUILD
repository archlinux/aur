# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <osam -at- chrisarndt -dot- de>

_projname=TIME-12
_dirname=${_projname//-}  # TIME12
pkgbase=${_dirname,,}  # time2
pkgname=($pkgbase $pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
pkgver=1.2.3
pkgrel=1
pkgdesc="A delay modulator plugin and app for stuttering, tape-stop, glitch, scratch, reverse, and pitch-shift effects"
arch=(x86_64 aarch64)
url="https://github.com/tiagolr/$pkgbase"
license=(GPL-3.0-only)
depends=(fontconfig freetype2 glibc libgcc libstdc++ libx11 libxcursor libxext libxrandr
         libxrender libxinerama)
makedepends=(alsa-lib cmake ninja)
checkdepends=(lv2lint)
groups=(pro-audio)
_juce_hash='10a589619b452c261b2940767eb253171eb5a823'
source=("$pkgbase-$pkgver.tar.gz::https://github.com/tiagolr/$pkgbase/archive/refs/tags/v$pkgver.tar.gz"
        "JUCE-$_juce_hash.tar.gz::https://github.com/juce-framework/JUCE/archive/$_juce_hash.tar.gz"
)
sha256sums=('a774fd4fc354acb52fcc23423ebfe878a71a8cedaffe19717f5c92e8babe4a88'
            'c7616aaec86e74d5e9ad6ee7a34969111daaab5bd85414fa9c1097d8d71ca463')
_plugin_uri="$url"

prepare() {
  cd $pkgbase-$pkgver
  rm -rf libs/JUCE; ln -sf "$srcdir"/JUCE-$_juce_hash libs/JUCE

  # Disable copying of LV2/VST3 plugins to ~/.{lv2,vst3}
  sed -e "s/COPY_PLUGIN_AFTER_BUILD TRUE/COPY_PLUGIN_AFTER_BUILD FALSE/" \
    -i CMakeLists.txt
}

build() {
  cmake \
    -B $pkgbase-build \
    -S $pkgbase-$pkgver \
    -G Ninja \
    -W no-author \
    -D CMAKE_INSTALL_PREFIX=/usr \
    -D CMAKE_BUILD_TYPE=${TIME12_BUILD_TYPE:-None}
  cmake --build $pkgbase-build ${TIME12_BUILD_TYPE:+--config ${TIME12_BUILD_TYPE}}
}

check() {
  cd $pkgbase-build

  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker)

  mkdir -p .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  ln -vsf "$PWD"/${_dirname}_artefacts/${TIME12_BUILD_TYPE:-None}/LV2/$_projname.lv2 .lv2
  echo "Checking $_projname.lv2 with lv2lint ..."
  LV2_PATH="$PWD"/.lv2 lv2lint \
    -M pack \
    -t "Parameter Range" \
    -s "_Z*" \
    "$_plugin_uri"
}

package_time12() {
  depends=($pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
  install -vDm 644 $pkgbase-$pkgver/README.md -t "$pkgdir"/usr/share/doc/$pkgname
}

package_time12-lv2() {
  pkgdesc+=' - LV2'
  groups+=(lv2-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('lv2-host: to load LV2 plugin')
  install -vDm 644 \
    $pkgbase-build/${_dirname}_artefacts/${TIME12_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.ttl \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${TIME12_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.so \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
}

package_time12-standalone() {
  pkgdesc+=' - Standalone'
  optdepends+=('jack: to use with JACK')
  depends+=(libasound.so libfontconfig.so libfreetype.so)
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${TIME12_BUILD_TYPE:-None}/Standalone/$_projname \
    -t "$pkgdir"/usr/bin
  ln -sfv $_projname "$pkgdir"/usr/bin/${_projname,,}
}

package_time12-vst3() {
  pkgdesc+=' - VST3'
  groups+=(vst3-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('vst3-host: to load VST3 plugin')
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${TIME12_BUILD_TYPE:-None}/VST3/$_projname.vst3/Contents/$CARCH-linux/*.so \
    -t "$pkgdir"/usr/lib/vst3/$_projname.vst3/Contents/$CARCH-linux
}
