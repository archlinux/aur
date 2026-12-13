# Maintainer: Parker Young <parker at parker8283 dot net>

pkgname=dolphin-memory-engine
_appid="io.github.aldelaro5.${pkgname}"
pkgver=2026.12.10
pkgrel=1
pkgdesc="Dolphin emulator memory searcher"
arch=(x86_64)
url="https://github.com/aldelaro5/dolphin-memory-engine"
license=('MIT')
depends=(bash glibc hicolor-icon-theme libgcc_s.so libstdc++.so qt6-base qt6-svg)
makedepends=(cmake git)
optdepends=()
install="${pkgname}.install"
source=("git+https://github.com/aldelaro5/dolphin-memory-engine.git#tag=${pkgver}"
        "0001-desktop-exec.patch")
sha256sums=('ffbaf11da27e6bf64e1da94d3221da6d161f584a8d623753abbb4eab72818a95'
            'd68b448974a3404a3c82758092feb5de5c05ec2d5b1bbff14440cd0d228834eb')

prepare() {
  cd "${pkgname}"
  patch -Np1 -i ../0001-desktop-exec.patch
}

build() {
  export APP_VERSION="${pkgver}"
  local cmake_options=(
    -B build
    -S Source
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
  )

  cd "${pkgname}"
  cmake "${cmake_options[@]}"
  cmake --build build --parallel
}

package() {
  cd "${pkgname}"
  install -Dm 755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm 644 ".github/assets/${_appid}.desktop" "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm 644 ".github/assets/${_appid}.appdata.xml" "${pkgdir}/usr/share/metainfo/${_appid}.appdata.xml"
  install -Dm 644 Source/Resources/logo.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
  install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
