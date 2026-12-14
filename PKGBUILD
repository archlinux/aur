
# Maintainer: Joe Pizzimenti <joe.pizzimenti2 at gmail dot com>

_pkgname=eglantine

pkgname=eglantine-daily-pgo-bin
pkgver=20261213
pkgrel=1
pkgdesc="Nintendo Switch 2 emulator binary (daily PGO build)."
arch=('x86_64')
url="https://github.com/Eglantine-Community/Eglantine"
license=('GPL-3.0-or-later')

depends=(
  'brotli'
  'hicolor-icon-theme'
  'libdrm'
  'libglvnd'
  'libpulse'
  'libusb'
  'libva'
  'libvdpau'
  'libx11'
  'lz4'
  'qt6-base>=6.8'
  'qt6-charts'
  'qt6-svg'
  'vulkan-driver'
  'vulkan-icd-loader'
  'zlib'
)

optdepends=(
  'pulse-native-provider: PulseAudio-compatible audio server (e.g. PipeWire or PulseAudio)'
)

makedepends=('patchelf')

conflicts=(
  'eglantine'
  'eglantine-bin'
  'eglantine-git'
  'eglantine-pgo-bin'
)

provides=('eglantine')

options=('!strip' '!debug')

_tag="daily-${pkgver}"
_archive="${_pkgname}_${_tag}_linux-${CARCH}-pgo.tar.gz"

source=(
  "${_archive}::${url}/releases/download/${_tag}/${_archive}"
  "dev.eglantine.eglantine.desktop::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eglantine.eglantine.desktop"
  "dev.eden_emu.eden.svg::https://raw.githubusercontent.com/Eglantine-Community/Eglantine/nx2/dist/dev.eden_emu.eden.svg"
)

sha256sums=('8685d23835299bf20eaa5e9e719ad84b68e416949cfa3589cc14f348358f8281'
            'fc112e7ab1d405045c72ea8ea748c781ab570c82016a733fbd9ccaebf43214b7'
            'cfb13fb470acc7b45bc8708ff2839c9ff85dbf711166b3009d1c3d716b3f8c5a')

package() {
  # Install the upstream executables.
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

  # Provide the main executable in PATH.
  install -d "${pkgdir}/usr/bin"

  ln -s "/usr/lib/${pkgname}/eglantine" \
    "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop integration.
  install -Dm644 "${srcdir}/dev.eglantine.eglantine.desktop" \
    "${pkgdir}/usr/share/applications/dev.eglantine.eglantine.desktop"

  sed -i \
    -e "s|^Exec=.*|Exec=/usr/bin/${_pkgname} %U|" \
    -e "s|^Icon=.*|Icon=dev.eglantine.eglantine|" \
    "${pkgdir}/usr/share/applications/dev.eglantine.eglantine.desktop"

  install -Dm644 "${srcdir}/dev.eden_emu.eden.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/dev.eglantine.eglantine.svg"
}
