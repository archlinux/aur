# Maintainer: robertfoster
pkgname=meshcore-open-bin
_pkgname="${pkgname%-bin}"
pkgver=99.0.6 # renovate: datasource=github-releases depName=zjs81/meshcore-open extractVersion=^BETA-(?<version>.+)$
_build=32 # pubspec.yaml build number, part of the asset name; bump it with pkgver
pkgrel=1
pkgdesc="Open-source Flutter client for MeshCore LoRa mesh networking devices"
arch=('x86_64')
url="https://github.com/zjs81/meshcore-open"
license=('MIT')
depends=('glibc' 'gtk3' 'libgcc' 'libgomp' 'libstdc++' 'xdg-user-dirs' 'zlib')
optdepends=('vulkan-icd-loader: GPU acceleration for on-device message translation')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip')
# Since 99.0.6 the only Linux asset is an AppImage; usr/bin in it is the Flutter bundle.
source=("${pkgname}-${pkgver}.AppImage::${url}/releases/download/BETA-${pkgver}/${_pkgname}-${pkgver}%2B${_build}-linux-x86_64.AppImage"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/zjs81/meshcore-open/BETA-${pkgver}/LICENSE"
  "${_pkgname}.desktop")

prepare() {
  cd "${srcdir}"
  chmod +x "${pkgname}-${pkgver}.AppImage"
  "./${pkgname}-${pkgver}.AppImage" --appimage-extract >/dev/null

  cd squashfs-root/usr/bin

  # xdg-user-dirs provides it
  rm xdg-user-dir

  # upstream duplicates every versioned library as a full copy
  rm lib/libonnxruntime.so.1.*
  local _soname
  for _soname in lib/*.so.0 lib/libonnxruntime.so.1; do
    ln -sf "${_soname##*/}" "${_soname%.[01]}"
  done
}

package() {
  install -d "${pkgdir}/usr/lib/${_pkgname}" "${pkgdir}/usr/bin"
  # only the bundle: the libraries in usr/lib are Ubuntu copies of system ones
  cp -a "${srcdir}/squashfs-root/usr/bin/." "${pkgdir}/usr/lib/${_pkgname}/"
  ln -s "/usr/lib/${_pkgname}/meshcore_open" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${srcdir}/squashfs-root/usr/bin/data/flutter_assets/assets/images/mesh-icon.png" \
    "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('92a12ff01079c2da3a1877585b3be1a0cbada433ac60ee526da59747e874a3fd'
            '00fb1faaf18628b7be50522b3ae5c42af771ac3bb1e7907dd35338f39fb000fa'
            '42ab4bb9a565b5caa26d77cca02d7cdc044b7b2703275e500ef579b699c62d36')
