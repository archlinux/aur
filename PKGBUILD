# Maintainer: OSAMC <https://github.com/osam-cologne/archlinux-proaudio>
# Contributor: Christopher Arndt <aur -at- chrisarndt -dot- de>

_name=DIE-Plugins
pkgname=${_name,,}
pkgdesc="DISTRHO Imported Effect Plugins, Ardour's plugins without Ardour"
pkgver=1.1
pkgrel=4
arch=(x86_64 aarch64)
url="https://github.com/DISTRHO/$_name"
license=(GPL-2.0-or-later)
groups=(lv2-plugins pro-audio)
depends=(glibc glib2 libsndfile)
makedepends=(lv2)
checkdepends=(lv2lint)
optdepends=('lv2-host: for loading LV2 plugins')
source=("$_name-$pkgver.tar.gz::https://github.com/DISTRHO/$_name/archive/refs/tags/v$pkgver.tar.gz"
        'die-plugins-maintainer-mod-brand.patch::https://github.com/DISTRHO/DIE-Plugins/pull/1.diff')
sha256sums=('bef945fd7534a4bdaacd6bc57548ac3a9da97446c2b2e5a56b27ebfa2092a49a'
            'ee961e520e0bf0d98899fcc284cf7d4dbad6b59d0d98ed1ab1d4411889ead12a')

prepare() {
  cd $_name-$pkgver
  patch -p1 -N -r - -i "$srcdir"/die-plugins-maintainer-mod-brand.patch
}

build() {
  cd $_name-$pkgver
  make
}

check() {
  cd $_name-$pkgver

  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker)
  local plugins=(
    'a-comp'
    'a-comp#stereo'
    'a-delay'
    'a-eq'
    'a-exp'
    'a-exp#stereo'
    'a-fluidsynth'
    'a-reverb'
  )
  mkdir -p .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  for _plug in ${plugins[@]}; do
    if [ "${_plug#*#}" != "stereo" ]; then
      ln -vsf "${PWD}"/bin/distrho-$_plug.lv2 .lv2/
    fi
    echo "Checking urn:distrho:$_plug with lv2lint ..."
    # Ignore failures
    LV2_PATH="${PWD}/.lv2" lv2lint -M pack -t "Plugin License" "urn:distrho:$_plug" || :
  done
}

package() {
  depends+=(libglib-2.0.so libsndfile.so)
  cd $_name-$pkgver
  make DESTDIR="$pkgdir" PREFIX="/usr" install
  chmod +x "$pkgdir"/usr/lib/lv2/*.lv2/*.so
}
