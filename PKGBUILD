# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: aliu <aaronliu 0 1 3 0  gmail com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>
# Contributor: Alessandro Marchioro <marciozgaming@gmail.com>
# Contributor: Cp Dong <cp-dong at outlook dot com>

pkgname=apple-fonts
pkgdesc='Fonts for Apple platforms, including San Francisco and New York typefaces'
pkgver=2026.12.15
declare -gA _fntver
_fntver["SFProFonts"]=27.3.1796975369
_fntver["SFCompactFonts"]=27.3.1796975360
_fntver["SF Mono Fonts"]=6.0.1.1726709071
_fntver["NY Fonts"]=6.0.1.1726709071
pkgrel=1
url='https://developer.apple.com/fonts/'
arch=(any)
license=('LicenseRef-Apple-Fonts-License-Agreement')
makedepends=('7zip' 'libarchive')
provides=(
  'ttf-font'
  "otf-san-francisco=${_fntver[SFProFonts]}"
  "otf-san-francisco-mono=${_fntver["SF Mono Fonts"]}"
  "otf-new-york=${_fntver["NY Fonts"]}"
)
conflicts=(
  'otf-san-francisco'
  'otf-san-francisco-mono'
  'otf-new-york'
)
options=(!strip !debug)
_source_url='https://devimages-cdn.apple.com/design/resources/download'
source=("SF-Pro-${_fntver[SFProFonts]}.dmg::${_source_url}/SF-Pro.dmg"
        "SF-Compact-${_fntver[SFCompactFonts]}.dmg::${_source_url}/SF-Compact.dmg"
        "SF-Mono-${_fntver["SF Mono Fonts"]}.dmg::${_source_url}/SF-Mono.dmg"
        "NY-${_fntver["NY Fonts"]}.dmg::${_source_url}/NY.dmg")
b2sums=('6f7203c355b7fcf1adc9b0de66be0cef97714dbb3858c1add11cb6bbc95af511e065e6f2b6f81e76aed3079d2c4ce84bc5e09345e94fa45e72c8a63c88633f74'
        'ca1144db7b7e683a7235ff5c98db414b26e1d80732eef0bbf0a9a302533c5d0c538d05315454e9df67e0d3369c83669410d2391e34b888da644974c7dce4eae2'
        '30173a54d20baff87ed6e307beeeb92a6073bd618e8db805d8d0cf9329a962956e787ca569fcfbf3d80f4f66c5a441c3febfc7d72441460b58dd68189dc67f80'
        '032b9cd4f116962dff5dffeb90d0493240d35f3f4446bced65cfd9fc7547fdef4ea9746228af5325d301d910e6c92f5cc3bc71dd8383f9234b24263c03a864b5')

prepare() {
  local archive
  for archive in "${source[@]%%::*}"; do
    7z e -bd "${archive}" '*.pkg' '*/*.pkg' -y
    echo ":: Extracted ${archive}"
  done
}

build() {
  mkdir fonts licenses
  local package fntver
  for package in "${!_fntver[@]}"; do
    mkdir "${srcdir}/${package}"
    cd "${srcdir}/${package}"

    bsdtar -xvf "../${package}.pkg" Resources/English.lproj/License.rtf "*.pkg/"
    mv -v Resources/English.lproj/License.rtf "${srcdir}/licenses/LICENSE.${package// /}.rtf"

    cd ./*.pkg/
    fntver=$(sed -nE '/<pkg-info(\s|$)/,/>/ s/^(.*\s)?version="([^"]+)".*$/\2/ p' PackageInfo)

    bsdtar -xvf Payload Library/Fonts/
    mv Library/Fonts/* "${srcdir}/fonts/"

    echo ":: ${package} version ${fntver}"
    if [[ ${fntver} != "${_fntver[${package}]}" ]]; then
      echo -e \
        "${YELLOW}:::${ALL_OFF} ${BOLD}expected version ${_fntver[${package}]}," \
        "consider flagging out-of-date${ALL_OFF}" >&2
    fi
    echo
  done
}

package() {
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}/licenses"/*
  install -Dm644 -t "${pkgdir}/usr/share/fonts/apple" "${srcdir}/fonts"/*
}
