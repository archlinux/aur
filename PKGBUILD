# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>
# Contributor: Alessandro Marchioro <marciozgaming@gmail.com>
# Contributor: Cp Dong <cp-dong at outlook dot com>

pkgname=apple-fonts
pkgdesc='Fonts for Apple platforms, including San Francisco and New York typefaces'
pkgver=7.0.6
pkgrel=1
url='https://developer.apple.com/fonts/'
arch=(any)
license=('LicenseRef-Apple-Fonts-License-Agreement')
makedepends=('7zip' 'libarchive')
provides=('ttf-font')
_source_url='https://devimages-cdn.apple.com/design/resources/download'
source=("SF-Pro-${pkgver}.dmg::${_source_url}/SF-Pro.dmg"
        "SF-Compact-${pkgver}.dmg::${_source_url}/SF-Compact.dmg"
        "SF-Mono-${pkgver}.dmg::${_source_url}/SF-Mono.dmg"
        "NY-${pkgver}.dmg::${_source_url}/NY.dmg")
noextract=("${source[@]%%::*}")
sha256sums=('a9094f0de9b789d73544ee50fc52a0884d4a9f7fcf62de52974e3204f3a74a62'
            '2c89003967be59a6867aa5de12066352d9a6b44b785cf2b9ff88ef0d77ff28fc'
            '6d4a0b78e3aacd06f913f642cead1c7db4af34ed48856d7171a2e0b55d9a7945'
            '1c2eedb4526cc0f326f8b7ea978f5a433756476a2c8c56072537608edb88f8f4')

prepare() {
  local archive
  for archive in *.dmg; do
    7z e "${archive}" '*.pkg' '*/*.pkg' -y
    echo ":: Extracted ${archive}"
  done
}

build() {
  mkdir fonts licenses
  local package fntver
  for package in *.pkg; do
    package=${package%.pkg}
    mkdir "${srcdir}/${package}"
    cd "${srcdir}/${package}"

    bsdtar -xvf "../${package}.pkg" Resources/English.lproj/License.rtf "*.pkg/"
    mv -v Resources/English.lproj/License.rtf "${srcdir}/licenses/LICENSE.${package// /}.rtf"

    cd ./*.pkg/
    fntver=$(grep -o -e ' version=".*">' PackageInfo)
    fntver=${fntver:10:-2}

    bsdtar -xvf Payload Library/Fonts/
    mv -v Library/Fonts/* "${srcdir}/fonts/"

    echo ":: ${package} version ${fntver}"
    echo
  done
}

package() {
  install -v -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}/licenses"/*
  install -v -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" "${srcdir}/fonts"/*
}
