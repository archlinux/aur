# Maintainer: D. Can Celasun <can[at]dcc[dot]im>

pkgname=helixscreen-bin
_pkgname=helixscreen
pkgver=1.1.3
pkgrel=1
pkgdesc="Touchscreen interface for Klipper 3D printers, running in a desktop window"
arch=('x86_64')
url="https://helixscreen.org"
license=('GPL-3.0-or-later')
depends=(
  'ca-certificates'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libusb'
  'libx11'
  'libxcursor'
  'libxext'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'wayland'
  'zlib'
)
optdepends=(
  'bluez-libs: Bluetooth support'
  'libpulse: sound through PulseAudio or PipeWire'
  'alsa-lib: sound through ALSA'
  'mesa: 3D G-code preview (falls back to 2D without OpenGL ES)'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}.zip::https://github.com/prestonbrown/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-x86-desktop.zip"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/prestonbrown/${_pkgname}/v${pkgver}/LICENSE"
  "${_pkgname}.sh"
  "${_pkgname}.desktop"
)
noextract=("${_pkgname}-${pkgver}.zip")
sha256sums=('bbf522acb0f614269a1c173baaab48be4660139badfb955475697771fc9d36cf'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '38a4cd71ca3b568105504857463dc68508894a5ad03cca2ee0c86f4f6cbedf06'
            '17f859365a03201cef032d7aee6f685b1af07e6e20a3fe1a6b7f5d30fb62f7ce')

prepare() {
  rm -rf payload
  mkdir payload
  bsdtar -xf "${_pkgname}-${pkgver}.zip" -C payload
}

package() {
  local _dest="${pkgdir}/opt/${_pkgname}"

  install -d "${_dest}"
  # certs/ is left out: without the bundled CA file the app uses the system
  # bundle at /etc/ssl/certs/ca-certificates.crt.
  cp -a payload/{assets,bin,config,ui_xml,release_info.json} "${_dest}/"

  # Kiosk-only pieces: system services, udev and polkit rules, and helpers
  # for specific printer firmwares. A desktop window uses none of them.
  rm -f "${_dest}"/bin/helix-launcher.sh \
        "${_dest}"/bin/helix-moonraker-service.sh \
        "${_dest}"/config/*.{service,path,init,rules,pkla} \
        "${_dest}"/config/{ensure-polkit-rule,fix-user-config-owner,refresh-service-units,qidi-3mf-thumbs-units}.sh \
        "${_dest}"/config/{helixscreen-k2-procd-shim,helixscreen-ustreamer-k2}.sh \
        "${_dest}"/config/qidi_3mf_thumbs.py

  install -vDm755 "${_pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname}"
  ln -s "${_pkgname}" "${pkgdir}/usr/bin/helix-screen"

  install -vDm644 "${_pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
  local _size
  for _size in 64 128 256; do
    install -vDm644 "payload/assets/images/helix-icon-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/${_pkgname}.png"
  done

  install -vDm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
