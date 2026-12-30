# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <osam -at- chrisarndt -dot- de>

_projname=QDelay
_dirname=$_projname  # QDelay
pkgbase=${_dirname,,}  # qdelay
pkgname=($pkgbase $pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
pkgver=1.2.3
pkgrel=1
pkgdesc="A stereo dual-delay plugin and app with many features"
arch=(x86_64 aarch64)
url="https://github.com/tiagolr/$pkgbase"
license=(GPL-3.0-only)
depends=(fontconfig freetype2 glibc libgcc libstdc++ libx11 libxcursor libxext libxrandr
         libxrender libxinerama)
makedepends=(alsa-lib cmake ninja)
checkdepends=(lv2lint)
groups=(pro-audio)
_juce_hash='29396c22c93392d6738e021b83196283d6e4d850'
source=("$pkgbase-$pkgver.tar.gz::https://github.com/tiagolr/$pkgbase/archive/refs/tags/v$pkgver.tar.gz"
        "JUCE-$_juce_hash.tar.gz::https://github.com/juce-framework/JUCE/archive/$_juce_hash.tar.gz"
)
sha256sums=('8d760e37b9e59d2ce179c87e2b2593a52c59c8ac425f8d2df4c626ada93992d0'
            '97cc01e0fe15278f6edadc895a3cf0aac2fd98bcd023823384d5ca7025beb91c')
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
    -D CMAKE_BUILD_TYPE=${QDELAY_BUILD_TYPE:-None}
  cmake --build $pkgbase-build ${QDELAY_BUILD_TYPE:+--config ${QDELAY_BUILD_TYPE}}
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

  ln -vsf "$PWD"/${_dirname}_artefacts/${QDELAY_BUILD_TYPE:-None}/LV2/$_projname.lv2 .lv2
  echo "Checking $_projname.lv2 with lv2lint ..."
  LV2_PATH="$PWD"/.lv2 lv2lint \
    -M pack \
    -t "Parameter Range" \
    -s "_Z*" \
    "$_plugin_uri"
}

package_qdelay() {
  depends=($pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
  install -vDm 644 $pkgbase-$pkgver/README.md -t "$pkgdir"/usr/share/doc/$pkgname
  install -vDm 644 $pkgbase-$pkgver/doc/*.png -t "$pkgdir"/usr/share/doc/$pkgname/doc
}

package_qdelay-lv2() {
  pkgdesc+=' - LV2'
  groups+=(lv2-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('lv2-host: to load LV2 plugin')
  install -vDm 644 \
    $pkgbase-build/${_dirname}_artefacts/${QDELAY_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.ttl \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${QDELAY_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.so \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
}

package_qdelay-standalone() {
  pkgdesc+=' - Standalone'
  optdepends+=('jack: to use with JACK')
  depends+=(libasound.so libfontconfig.so libfreetype.so)
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${QDELAY_BUILD_TYPE:-None}/Standalone/$_projname \
    -t "$pkgdir"/usr/bin
  ln -sfv $_projname "$pkgdir"/usr/bin/${_projname,,}
}

package_qdelay-vst3() {
  pkgdesc+=' - VST3'
  groups+=(vst3-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('vst3-host: to load VST3 plugin')
  install -vDm 755 \
    $pkgbase-build/${_dirname}_artefacts/${QDELAY_BUILD_TYPE:-None}/VST3/$_projname.vst3/Contents/$CARCH-linux/*.so \
    -t "$pkgdir"/usr/lib/vst3/$_projname.vst3/Contents/$CARCH-linux
}
