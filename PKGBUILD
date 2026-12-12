
# Maintainer: Joe Pizzimenti <joe.pizzimenti2 at gmail dot com>

_pkgname=eglantine

pkgname=eglantine-pgo-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="Nintendo Switch 2 emulator binary (stable PGO build)."
arch=('x86_64')
url="https://github.com/Eglantine-Community/Eglantine"
license=('GPL-3.0-or-later')

depends=(
  'alsa-lib'
  'brotli'
  'hicolor-icon-theme'
  'libdrm'
  'libglvnd'
  'libpulse'
  'libusb'
  'libva'
  'libvdpau'
  'libx11'
  'libxkbcommon'
  'lz4'
  'opus'
  'qt6-base>=6.8'
  'qt6-charts>=6.8'
  'vulkan-icd-loader'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
)

makedepends=('patchelf')

conflicts=(
  'eglantine'
  'eglantine-bin'
  'eglantine-daily-pgo-bin'
  'eglantine-git'
)

provides=('eglantine')

options=('!strip' '!debug')

_tag="v${pkgver}"
_archive="${_pkgname}_${_tag}_linux-${CARCH}-pgo.tar.gz"

source=(
  "${_archive}::${url}/releases/download/${_tag}/${_archive}"
  "dev.eglantine.eglantine.desktop::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eglantine.eglantine.desktop"
  "dev.eden_emu.eden.svg::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eden_emu.eden.svg"
)

sha256sums=('51cdbd6400d5ef81fca0dc9e815e5c11920b04e6f3e6b9d6f47e0fe99fec270e'
            'fc112e7ab1d405045c72ea8ea748c781ab570c82016a733fbd9ccaebf43214b7'
            'cfb13fb470acc7b45bc8708ff2839c9ff85dbf711166b3009d1c3d716b3f8c5a')

package() {
  # Install the upstream executables in the package's private directory.
  install -Dm755 "${srcdir}/eglantine" \
    "${pkgdir}/usr/lib/${pkgname}/eglantine"

  if [[ -f "${srcdir}/eden-cli" ]]; then
    install -Dm755 "${srcdir}/eden-cli" \
      "${pkgdir}/usr/lib/${pkgname}/eden-cli"
  fi

  # Replace the upstream build-runner RPATH.
  patchelf --set-rpath '/usr/lib' \
    "${pkgdir}/usr/lib/${pkgname}/eglantine"

  if [[ -f "${pkgdir}/usr/lib/${pkgname}/eden-cli" ]]; then
    patchelf --set-rpath '/usr/lib' \
      "${pkgdir}/usr/lib/${pkgname}/eden-cli"
  fi

  # Provide the main executable in the user's PATH.
  install -d "${pkgdir}/usr/bin"

  ln -s "/usr/lib/${pkgname}/eglantine" \
    "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop integration.
  install -Dm644 "${srcdir}/dev.eglantine.eglantine.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  sed -i \
    -e "s|^Exec=.*|Exec=/usr/bin/${_pkgname} %U|" \
    -e "s|^Icon=.*|Icon=dev.eglantine.eglantine|" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  install -Dm644 "${srcdir}/dev.eden_emu.eden.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/dev.eglantine.eglantine.svg"
}
