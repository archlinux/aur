# Maintainer: robertfoster
pkgname=gengine
pkgver=0.5.1
pkgrel=2
pkgdesc="Open-source engine reimplementation for Sierra's Gabriel Knight 3 (requires original game data)"
arch=('x86_64')
url="https://github.com/kromenak/gengine"
license=('GPL-3.0-or-later' 'LicenseRef-FMOD')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libgl' 'libstdc++')
makedepends=('cmake' 'git' 'patchelf')
options=('!strip')
source=("${pkgname}::git+${url}#tag=v${pkgver}"
  "${pkgname}.sh"
  "${pkgname}.desktop")
sha256sums=('dc363ac70df008ca4eacf312d31d46f5c2ed56f92ab39f0c27bd11099af106d2'
            '54a9a5b12eda12afbc841e9855429c904d71fb6cd51d5d60f1634fb316688e59'
            'ab9986488456256d5644a1c10accfb36f6211ce7198689457d6879d245984f39')

build() {
  cmake -S "${pkgname}" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_SKIP_RPATH=ON \
    -Wno-dev
  cmake --build build --target gk3
}

package() {
  local _dest="${pkgdir}/opt/${pkgname}"

  install -Dm755 build/gk3 "${_dest}/gk3"
  # shellcheck disable=SC2016 # literal $ORIGIN for the dynamic loader
  patchelf --set-rpath '$ORIGIN' "${_dest}/gk3"

  # Bundled prebuilt libraries (ffmpeg 4.x, FMOD, GLEW, SDL2, libpng, zlib)
  for _lib in ffmpeg/lib/linux fmod/lib/linux GLEW/lib/linux \
    libpng/linux/lib SDL/linux/lib zlib/linux/lib; do
    cp -P "${pkgname}/Libraries/${_lib}"/*.so* "${_dest}/"
  done

  cp -R "${pkgname}/Assets" "${_dest}/Assets"
  install -Dm644 "${pkgname}/GK3.ini" "${_dest}/GK3.ini"

  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "${srcdir}/${pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "${pkgname}/Publish/Mac/Assets.xcassets/AppIcon.appiconset/icon-128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"

  install -Dm644 "${pkgname}/LICENSE.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
  install -Dm644 "${pkgname}/Publish/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
