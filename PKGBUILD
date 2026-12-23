# Maintainer: SpotlightKid <aur -at- chrisarndt -dot de>
# Maintainer: redtide <redtid3@gmail.com>
# Contributor: Jean Pierre Cimalando <jp-dev@inbox.ru>

# Based on official PKGBUILD by dvzrv at
# https://gitlab.archlinux.org/archlinux/packaging/packages/sfizz/

_pkgname=sfizz
_gitname=$_pkgname-ui
pkgbase=$_pkgname-git
pkgname=(
  sfizz-git
  sfizz-{lv2,vst3}-git
  pd-sfizz-git
)
pkgver=1.2.3.r26.g91e952e
pkgrel=1
pkgdesc="SFZ based sampler (git version)"
url="https://sfz.tools/sfizz"
arch=(x86_64)
license=(BSD-2-Clause)
makedepends=(
  cairo
  cmake
  cxxopts
  fontconfig
  freetype2
  ghc-filesystem
  git
  glib2
  glibc
  harfbuzz
  jack
  libgcc
  libice
  libsm
  libstdc++
  libx11
  libxcb
  libxext
  libxkbcommon
  libxkbcommon-x11
  lv2
  ninja
  pango
  pugixml
  simde
  wavpack
  xcb-util
  xcb-util-cursor
  xcb-util-keysyms
)
checkdepends=(
  lv2lint
)
source=(
  $_gitname::git+https://github.com/sfztools/sfizz-ui
)
sha512sums=('SKIP')

_plugin_uris=(
  "http://sfztools.github.io/sfizz"
  "http://sfztools.github.io/sfizz-multi"
)

_pick() {
  local p="$1" f d; shift
  for f; do
    d="$srcdir/$p/${f#$pkgdir/}"
    mkdir -p "$(dirname "$d")"
    mv "$f" "$d"
    rmdir -p --ignore-fail-on-non-empty "$(dirname "$f")"
  done
}

pkgver() {
  cd $_gitname
  ( set -o pipefail
    git describe --long --tags 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  )
}


prepare() {
  export CPM_SOURCE_CACHE="$srcdir/cpm-cache"
  local cmake_options=(
    -G "Ninja Multi-Config"
    -D CMAKE_INSTALL_PREFIX=/usr
    -D SFIZZ_USE_SYSTEM_DEPS=ON
    -D PLUGIN_LV2=ON
    -D PLUGIN_LV2_UI=ON
    -D PLUGIN_VST3=ON
    -D PLUGIN_PUREDATA=ON
    -D SFIZZ_USE_SYSTEM_LV2=ON
    -S $_gitname
    -B $_pkgname-build
    -W no-author
  )
  cmake "${cmake_options[@]}"
}

build() {
  export CPM_SOURCE_CACHE="$srcdir/cpm-cache"
  cmake --build $_pkgname-build --config Release --parallel
}

check() {
  cd $_pkgname-build

  local lv2specs=(
    atom buf-size core data-access dynmanifest event instance-access log midi
    morph options parameters patch port-groups port-props resize-port schemas
    state time ui units uri-map urid worker kx-programs kx-properties)

  mkdir -p .lv2

  for spec in ${lv2specs[@]}; do
    ln -vsf /usr/lib/lv2/$spec.lv2 .lv2
  done

  ln -vsf "$(pwd)"/$_pkgname.lv2 .lv2
  for _uri in ${_plugin_uris[@]}; do
    echo "Checking $_uri with lv2lint ..."
    LV2_PATH="${PWD}/.lv2" lv2lint -s '_Z*' "$_uri"
  done
}

package_sfizz-git() {
  depends=(
    $_pkgname-{lv2,vst3}-git
    pd-$_pkgname-git
  )
  provides=($_pkgname)
  conflicts=($_pkgname)

  DESTDIR="$pkgdir" cmake --install $_pkgname-build

  (
    cd "$pkgdir"
    _pick $_pkgname-lv2-git usr/lib/lv2
    _pick $_pkgname-vst3-git usr/lib/vst3
    _pick pd-$_pkgname-git usr/lib/pd
  )

  install -vDm 644 $_gitname/LICENSE \
    -t "$pkgdir"/usr/share/licenses/$pkgname
}

package_pd-sfizz-git() {
  pkgdesc+=" - pd external"
  groups=(
    pd-externals
    pro-audio
  )
  depends=(
    libgcc
    libstdc++
    glibc
    pugixml
    wavpack
  )
  provides=(pd-$_pkgname)
  conflicts=(pd-$_pkgname)

  mv -v $pkgname/* "$pkgdir"
  install -vDm 644 $_gitname/LICENSE \
    -t "$pkgdir"/usr/share/licenses/$pkgname
  install -vDm 644 $_gitname/{AUTHORS,CONTRIBUTING,GOVERNANCE,README}.md \
    -t "$pkgdir"/usr/share/doc/$pkgname
}


package_sfizz-lv2-git() {
  pkgdesc+=" - LV2 plugin"
  groups=(
    lv2-plugins
    pro-audio
  )
  depends=(
    cairo
    fontconfig
    glib2
    glibc
    freetype2
    harfbuzz
    libgcc
    libice
    libsm
    libstdc++
    libx11
    libxcb
    libxext
    libxkbcommon
    libxkbcommon-x11
    lv2-host
    pango
    pugixml
    ttf-roboto
    wavpack
    xcb-util
    xcb-util-cursor
    xcb-util-keysyms
    zenity
  )
  provides=($_pkgname-lv2)
  conflicts=($_pkgname-lv2)

  mv -v $pkgname/* "$pkgdir"
  # devendor ttf-roboto
  ln -svf /usr/share/fonts/TTF/Roboto-Regular.ttf \
    "$pkgdir"/usr/lib/lv2/$_pkgname.lv2/Contents/Resources/Fonts
  install -vDm 644 $_gitname/LICENSE \
    -t "$pkgdir"/usr/share/licenses/$pkgname
  install -vDm 644 $_gitname/{AUTHORS,CONTRIBUTING,GOVERNANCE,README}.md \
    -t "$pkgdir"/usr/share/doc/$pkgname
}

package_sfizz-vst3-git() {
  pkgdesc+=" - VST3 plugin"
  groups=(
    pro-audio
    vst3-plugins
  )
  depends=(
    cairo
    fontconfig
    glib2
    glibc
    freetype2
    harfbuzz
    libgcc
    libice
    libsm
    libstdc++
    libx11
    libxcb
    libxext
    libxkbcommon
    libxkbcommon-x11
    pango
    pugixml
    ttf-roboto
    wavpack
    vst3-host
    xcb-util
    xcb-util-cursor
    xcb-util-keysyms
    zenity
  )
  provides=($_pkgname-vst3)
  conflicts=($_pkgname-vst3)

  mv -v $pkgname/* "$pkgdir"
  # devendor ttf-roboto
  ln -svf /usr/share/fonts/TTF/Roboto-Regular.ttf \
    "$pkgdir"/usr/lib/vst3/$_pkgname.vst3/Contents/Resources/Fonts/
  install -vDm 644 $_gitname/LICENSE \
    -t "$pkgdir"/usr/share/licenses/$pkgname
  install -vDm 644 $_gitname/{AUTHORS,CONTRIBUTING,GOVERNANCE,README}.md \
    -t "$pkgdir"/usr/share/doc/$pkgname/
}

