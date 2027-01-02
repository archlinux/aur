# Maintainer: manganeese <mangoiscute95@gmail.com>
# Contributor: Noah Heller <softwareenginer@pm.me>
_emsdk=4.0.12
pkgname=advantagescope-git
pkgver=27.0.0.rbeta.2.9.g3d5917d4e
pkgrel=1
epoch=
pkgdesc="robot diagnostics, log review/analysis, and data visualization application tool"
arch=(x86_64)
url="https://github.com/Mechanical-Advantage/AdvantageScope"
license=("LicenseRef-BSD-3.0-Clause-Noninfringement")
groups=()
_electron=electron39
depends=("$_electron" at-spi2-core bash glibc gtk3 hicolor-icon-theme libgcc libnotify libsecret libstdc++ libxss libxtst nss python3 xdg-utils)
makedepends=(emscripten git npm)
checkdepends=()
optdepends=()
provides=(advantagescope)
conflicts=(advantagescope)
replaces=()
backup=()
options=()
install=
changelog=
source=("git+$url.git"
        "advantagescope.desktop")
noextract=()
b2sums=('SKIP'
        '9a501c0358f06bdea2802fa6e783cec578171fc854c030e2bd6be53640d91948a6e32feec6a098ffdbca269f31da1102d4383bc47f5fe23446e90d211a23ac14')
validpgpkeys=()

prepare() {
  cd AdvantageScope
  npm pkg set homepage="https://github.com/Mechanical-Advantage/AdvantageScope"
  # apply all patches
  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    [[ $src = *.patch ]] || continue
    echo "Apply patch $src..."
    patch -Np1 < "../$src"
  done
  # remove emscripten version (previously a patch; don't want to update the patch each time the emscripten version is bumped since this is a -git package)
  sed -i "s/const EMSCRIPTEN_VERSION = \"\([0-9]\.\)*[0-9]\";/const EMSCRIPTEN_VERSION = \"\";/" wasmCompile.mjs
  npm ci
}

pkgver() {
  cd "AdvantageScope"
  printf "%s" "$(git describe --tags | cut -c2- | sed 's+-+.r+' | tr - .)"
}

build() {
  # get electron version for  electron-builder build
  local _ver="$(</usr/lib/${_electron}/version)"
  cd AdvantageScope
  # set up the version in the help GUI
  # Can't be in prepare, since pkgver() happens after prepare(), so leaving this in prepare()
  # would lead to the version being the pkgver before the git update showing up in the GUI.
  npm pkg set version="${pkgver/.r/+r}"

  # for wasm compilation, use -O2 and PIE (unless default emcc flags override them)
  # this doesn't fix the lack of PIE namcap warns of because a dependency (probably lzma-native)
  # is shipping a prebuilt native binary without PIE
  export EMCC_CFLAGS="-O2 -fPIE $EMCC_CFLAGS"

  local x86_64=x64
  npm run compile
  npm run wasm:compile
  npm run docs:build-embed
  export NODE_OPTIONS="--max-old-space-size=4096"
  npx electron-builder build --linux --"${!CARCH}" --dir $dist \
    -c.electronDist=/usr/lib/"$_electron" \
    -c.electronVersion="$_ver"
}

package() {
  local x86_64=linux-unpacked
  install -Dm644 -t "${pkgdir}/usr/share/applications" "${pkgname%-git}.desktop"
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${pkgname%-git}" <<EOF
#! /usr/bin/sh
unset ELECTRON_RUN_AS_NODE
exec $_electron "/usr/lib/${pkgname%-git}/app.asar" "\$@"
EOF
  cd AdvantageScope
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
  install -d "${pkgdir}/usr/lib/${pkgname%-git}/"
  cp -r dist/${!CARCH}/resources/* "${pkgdir}/usr/lib/${pkgname%-git}"
  cd icons/app/app-icons-linux
  # install all icons
  for i in *x*.png; do
    local dir=${i%.png}
    dir=${dir#icon_}
    install -Dm6444 "$i" "${pkgdir}/usr/share/icons/hicolor/${dir}/apps/advantagescope.png"
  done
}

# vim:set ts=2 sw=2 et:
