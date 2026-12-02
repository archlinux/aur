# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <osam -at- chrisarndt -dot- de>

_projname=RipplerX
pkgbase=${_projname,,}
pkgname=($pkgbase $pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
pkgver=1.5.20
pkgrel=1
pkgdesc="A synth app and plugin using models of acoustic resonators"
arch=(x86_64 aarch64)
url="https://githib.com/tiagolr/$pkgbase"
license=(GPL-3.0-only)
depends=(fontconfig freetype2 glibc libgcc libstdc++ libx11 libxcursor libxinerama libxrandr)
makedepends=(alsa-lib cmake ninja)
groups=(pro-audio)
_juce_hash='dabd5ad13cd869cba41046947fffc8e5ce5cd662'
_mts_esp_hash='2d7c013ebf4a076c35811e62293e8f819d053a91'
source=("$pkgbase-$pkgver.tar.gz::https://github.com/tiagolr/$pkgbase/archive/refs/tags/v$pkgver.tar.gz"
        "JUCE-$_juce_hash.tar.gz::https://github.com/juce-framework/JUCE/archive/$_juce_hash.tar.gz"
        "MTS-ESP-$_mts_esp_hash.tar.gz::https://github.com/ODDSound/MTS-ESP/archive/$_mts_esp_hash.tar.gz"
)
sha256sums=('d16327090a50c4506e3e99c9b056edcddc291c823d725b3c250a3fc7979d5fd2'
            '302949ee39f8fce798ee2bbd30445f8f31a4ecf4643463c68c54882020e16c13'
            '2f984fd6b4f7dc8f39bf4f087a994bdd73a1e8ad4d9e0de5ec4deaac56fa3282')

prepare() {
  cd $pkgbase-$pkgver
  rm -rf libs/JUCE; ln -sf "$srcdir"/JUCE-$_juce_hash libs/JUCE
  rm -rf libs/MTS-ESP; ln -sf "$srcdir"/MTS-ESP-$_mts_esp_hash libs/MTS-ESP

  # Disable copying of LV2/VST3 plugins to ~/.{lv2,vst3}
  sed -e "s/COPY_PLUGIN_AFTER_BUILD TRUE/COPY_PLUGIN_AFTER_BUILD FALSE/" \
    -i CMakeLists.txt
}

build() {
  cmake \
    -B $pkgbase-build \
    -S $pkgbase-$pkgver \
    -D CMAKE_INSTALL_PREFIX=/usr \
    -D CMAKE_BUILD_TYPE=${RIPPLERX_BUILD_TYPE:-None} \
    -G Ninja \
    -Wno-author
  cmake --build $pkgbase-build
}

package_ripplerx() {
  depends=($pkgbase-lv2 $pkgbase-standalone $pkgbase-vst3)
  install -vDm 644 $pkgbase-$pkgver/README.md -t "$pkgdir"/usr/share/doc/$pkgname
}

package_ripplerx-lv2() {
  pkgdesc+=' - LV2'
  groups+=(lv2-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('lv2-host: to load LV2 plugin')
  install -vDm 644 \
    $pkgbase-build/${_projname}_artefacts/${RIPPLERX_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.ttl \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
  install -vDm 755 \
    $pkgbase-build/${_projname}_artefacts/${RIPPLERX_BUILD_TYPE:-None}/LV2/$_projname.lv2/*.so \
    -t "$pkgdir"/usr/lib/lv2/$_projname.lv2
}

package_ripplerx-standalone() {
  pkgdesc+=' - Standalone'
  optdepends+=('jack: to use with JACK')
  depends+=(libasound.so libfontconfig.so libfreetype.so)
  install -vDm 755 \
    $pkgbase-build/${_projname}_artefacts/${RIPPLERX_BUILD_TYPE:-None}/Standalone/$_projname \
    -t "$pkgdir"/usr/bin
  ln -sfv $_projname "$pkgdir"/usr/bin/$pkgbase
}

package_ripplerx-vst3() {
  pkgdesc+=' - VST3'
  groups+=(vst3-plugins)
  depends+=(libfontconfig.so libfreetype.so)
  optdepends+=('vst3-host: to load VST3 plugin')
  install -vDm 755 \
    $pkgbase-build/${_projname}_artefacts/${RIPPLERX_BUILD_TYPE:-None}/VST3/$_projname.vst3/Contents/$CARCH-linux/*.so \
    -t "$pkgdir"/usr/lib/vst3/$_projname.vst3/Contents/$CARCH-linux
}
