# Maintainer: manganeese <mangoiscute95@gmail.com>
# Contributor: Noah Heller <softwareenginer@pm.me>
_emsdk=4.0.12
pkgname=advantagescope-git
pkgver=27.0.0.rbeta.1.21.g52326bedb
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
        "advantagescope.desktop"
        "remove-version.patch")
noextract=()
b2sums=('SKIP'
        '9a501c0358f06bdea2802fa6e783cec578171fc854c030e2bd6be53640d91948a6e32feec6a098ffdbca269f31da1102d4383bc47f5fe23446e90d211a23ac14'
        'ae21aa63b565622c0cb9ab90f13acb419422613486d99d37731b5361dd595d17af9a748b92a67ff497849620abb27e6c37fb0286eeea4e0fae9e52fb1510391d')
validpgpkeys=()

prepare() {
  _ver="$(</usr/lib/${_electron}/version)"
  cd AdvantageScope
  npm pkg set homepage="https://github.com/Mechanical-Advantage/AdvantageScope"
  npm pkg set version="${pkgver/.r/+r}"
  # apply all patches
  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    [[ $src = *.patch ]] || continue
    echo "Apply patch $src..."
    patch -Np1 < "../$src"
  done
  npm ci
}

pkgver() {
  cd "AdvantageScope"
  printf "%s" "$(git describe --tags | cut -c2- | sed 's+-+.r+' | tr - .)"
}

build() {
  cd AdvantageScope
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
exec $_electron "/usr/lib/${pkgname%-git}/app.asar" "\$@"
EOF
  cd AdvantageScope
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
  install -d "${pkgdir}/usr/lib/${pkgname%-git}/"
  cp -r dist/${!CARCH}/resources/* "${pkgdir}/usr/lib/${pkgname%-git}"
  cd icons/app/app-icons-linux
  for i in *x*.png; do
    local dir=${i%.png}
    dir=${dir#icon_}
    install -Dm6444 "$i" "${pkgdir}/usr/share/icons/hicolor/${dir}/apps/advantagescope.png"
  done
}

# vim:set ts=2 sw=2 et:
