# Maintainer: robertfoster
pkgname=meshcore-open-bin
_pkgname="${pkgname%-bin}"
pkgver=99.0.4 # renovate: datasource=github-releases depName=zjs81/meshcore-open extractVersion=^BETA-(?<version>.+)$
_build=30 # pubspec.yaml build number, part of the asset name; bump it with pkgver
pkgrel=1
pkgdesc="Open-source Flutter client for MeshCore LoRa mesh networking devices"
arch=('x86_64')
url="https://github.com/zjs81/meshcore-open"
license=('MIT')
depends=('gcc-libs' 'glibc' 'gtk3' 'xdg-user-dirs' 'zlib')
makedepends=('patchelf')
optdepends=('vulkan-icd-loader: GPU acceleration for on-device message translation')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/BETA-${pkgver}/${_pkgname}-${pkgver}%2B${_build}-linux-x64.tar.gz"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/zjs81/meshcore-open/BETA-${pkgver}/LICENSE"
  "${_pkgname}.desktop")

prepare() {
  cd "${srcdir}/${_pkgname}"

  # the bundle is AOT (lib/libapp.so carries the Dart snapshots), so the leftover
  # JIT kernel is 132 MiB of never-loaded payload
  rm data/flutter_assets/kernel_blob.bin

  # upstream ships build-host RUNPATHs, so these plugins cannot find the
  # libraries shipped next to them (libflutter_linux_gtk.so, libonnxruntime.so.1)
  # $ORIGIN is a literal for the dynamic linker, not a shell variable
  local _lib
  for _lib in libfile_selector_linux_plugin libflutter_onnxruntime_plugin \
    liburl_launcher_linux_plugin; do
    # shellcheck disable=SC2016
    patchelf --set-rpath '$ORIGIN' "lib/${_lib}.so"
  done

  # upstream duplicates every versioned library as a full copy
  local _soname
  for _soname in lib/*.so.0 lib/libonnxruntime.so.1; do
    ln -sf "${_soname##*/}" "${_soname%.[01]}"
  done
}

package() {
  install -d "${pkgdir}/usr/lib/${_pkgname}" "${pkgdir}/usr/bin"
  cp -a "${srcdir}/${_pkgname}/." "${pkgdir}/usr/lib/${_pkgname}/"
  ln -s "/usr/lib/${_pkgname}/meshcore_open" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${srcdir}/${_pkgname}/data/flutter_assets/assets/images/mesh-icon.png" \
    "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('41f3ba662e9666a601aa65a240a13345c5d0eb0590d379e674a0b231ea0083b7'
            '00fb1faaf18628b7be50522b3ae5c42af771ac3bb1e7907dd35338f39fb000fa'
            '42ab4bb9a565b5caa26d77cca02d7cdc044b7b2703275e500ef579b699c62d36')
