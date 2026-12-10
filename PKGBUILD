# Maintainer:

## options
: ${_use_sodeps:=false}

: ${_commit:=aff013f45d1aeb5ac6d3f6ea9c972278d29eb777} # migration06-01

_pkgname="aegisub"
pkgname="${_pkgname}-arch1t3cht"
pkgver=3.5.1
pkgrel=1
pkgdesc="A general-purpose subtitle editor with ASS/SSA support (arch1t3cht fork)"
url="https://github.com/arch1t3cht/Aegisub"
license=('BSD-3-Clause')
arch=('x86_64')

depends=(
  'alsa-lib'
  'boost-libs'
  'curl'
  'ffms2'
  'fftw'
  'fontconfig'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'hunspell'
  'icu'
  'libass'
  'libglvnd'
  'libportal'
  'libportal-gtk3'
  'libpulse'
  'openal'
  'portaudio'
  'uchardet'
  'wxwidgets-common'
  'wxwidgets-gtk3'
  'zlib'
)
makedepends=(
  'boost'
  'cmake'
  'git'
  'meson'
)
optdepends=(
  'avisynthplus: AviSynth source support'
  'vapoursynth-plugin-lsmashsource: VapourSynth source plugin'
  'vapoursynth-plugin-scxvid: VapourSynth plugin for keyframe generation'
  'vapoursynth-plugin-wwxd: VapourSynth plugin for keyframe generation'
)

provides=("$_pkgname")
conflicts=("$_pkgname")

options=('!lto')

_pkgsrc="arch1t3cht.aegisub"
source=("$_pkgsrc"::"git+https://github.com/arch1t3cht/Aegisub.git#commit=${_commit:?}")
sha256sums=('21a85ae8eef3f98d3483199157bfedd556f4c1216f1e000b3575b888edb22d6d')

prepare() {
  cd "$_pkgsrc"
  meson subprojects download luajit
}

build() {
  cd "$_pkgsrc"
  arch-meson build
  meson compile -C build
}

check() {
  cd "$_pkgsrc"
  meson test -C build --print-errorlogs --verbose "gtest main"
}

package() {
  if [[ "${_use_sodeps::1}" == "t" ]]; then
    eval "depends+=(
      'libGL.so'
      'libasound.so'
      'libass.so'
      'libboost_locale.so'
      'libcurl.so'
      'libffms2.so'
      'libfftw3.so'
      'libfontconfig.so'
      'libgio-2.0.so'
      'libglib-2.0.so'
      'libgobject-2.0.so'
      'libgtk-3.so'
      'libicui18n.so'
      'libicuuc.so'
      'libopenal.so'
      'libportal-gtk3.so'
      'libportal.so'
      'libportaudio.so'
      'libpulse.so'
      'libz.so'
    )"
  fi

  cd "$_pkgsrc"
  meson install -C build --destdir "$pkgdir"
  install -Dm644 LICENCE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
