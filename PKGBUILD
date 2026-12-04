# Maintainer: Joe Pizzimenti <joe.pizzimenti2@gmail.com>

_pkgname=eglantine
pkgname="eglantine-daily-pgo-bin"
pkgver=20261204
_tag="daily-${pkgver}"
pkgrel=1
pkgdesc="The Eglantine Nintendo Switch 2 emulator binary (daily PGO build)."
arch=('x86_64')
url="https://github.com/Eglantine-Community/Eglantine"
license=('GPL-3.0-or-later')
depends=(
  'brotli'
  'hicolor-icon-theme'
  'libdrm'
  'libglvnd'
  'libusb'
  'libva'
  'libvdpau'
  'libx11'
  'lz4'
  'qt6-base'
  'qt6-charts'
)
makedepends=('patchelf')
conflicts=('eglantine' 'eglantine-bin' 'eglantine-pgo-bin' 'eglantine-git')
provides=('eglantine')
options=('!strip' '!debug')

_archive="${_pkgname}-linux-x86_64-pgo.tar.gz"
source=(
  "${_archive}::${url}/releases/download/${_tag}/${_archive}"
  "dev.eglantine.eglantine.desktop::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eglantine.eglantine.desktop"
  "dev.eden_emu.eden.svg::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eden_emu.eden.svg"
)
sha256sums=('377c8de72f4dce5248d7a50dbb45d1a412603a4cbde7e1ce7bfd9e62bd26756f'
            'fc112e7ab1d405045c72ea8ea748c781ab570c82016a733fbd9ccaebf43214b7'
            'cfb13fb470acc7b45bc8708ff2839c9ff85dbf711166b3009d1c3d716b3f8c5a')

package() {
  install -dm755 "${pkgdir}/opt/${pkgname}"
  install -dm755 "${pkgdir}/usr/bin"
  install -dm755 "${pkgdir}/usr/share/applications"
  install -dm755 "${pkgdir}/usr/share/icons/hicolor/scalable/apps"

  install -Dm755 "${srcdir}/eglantine" "${pkgdir}/opt/${pkgname}/eglantine"
  if [[ -f "${srcdir}/eden-cli" ]]; then
    install -Dm755 "${srcdir}/eden-cli" "${pkgdir}/opt/${pkgname}/eden-cli"
  fi

  # Fix upstream hardcoded runner RPATH so binaries resolve system libraries
  if command -v patchelf &>/dev/null; then
    patchelf --set-rpath '/usr/lib' "${pkgdir}/opt/${pkgname}/eglantine"
    [[ -f "${pkgdir}/opt/${pkgname}/eden-cli" ]] && \
      patchelf --set-rpath '/usr/lib' "${pkgdir}/opt/${pkgname}/eden-cli"
  fi

  ln -s "/opt/${pkgname}/eglantine" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/dev.eglantine.eglantine.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  sed -i \
    -e "s|^Exec=.*|Exec=/usr/bin/${_pkgname} %U|" \
    -e "s|^Icon=.*|Icon=dev.eglantine.eglantine|" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  install -Dm644 "${srcdir}/dev.eden_emu.eden.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/dev.eglantine.eglantine.svg"
}
