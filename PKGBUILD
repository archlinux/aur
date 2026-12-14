# Maintainer: fix-undo <alejo.co@proton.me>
pkgname=amane-suzuha-bin
_pkgname=amane-suzuha
pkgver=0.1.2.custom.1
_tag="v${pkgver/.custom./-custom.}"
pkgrel=1
pkgdesc='Suzuha Wayland desktop shell built with the Amane framework'
arch=('x86_64')
url='https://codeberg.org/alejo-c/suzuha'
license=('MIT')
depends=(
  'fontconfig'
  'glibc'
  'libgcc'
  'libpulse'
  'libxkbcommon'
  'pam'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'niri: recommended Wayland compositor integration'
  'cava: audio visualizer widget'
  'wf-recorder: screen recording'
  'ddcutil: external monitor brightness control'
  'brightnessctl: display backlight control'
  'power-profiles-daemon: power profile switching'
  'networkmanager: Wi-Fi and network controls'
  'bluez: Bluetooth management'
  'ffmpeg: media conversion widget'
  'imagemagick: album art and wallpaper image processing'
  'curl: weather widget and lyrics lookup'
  'wl-clipboard: clipboard copy actions in launcher'
  'satty: screenshot annotation editor'
  'swappy: alternative screenshot annotation editor'
  'mpvpaper: video wallpapers'
  'fprintd: fingerprint lock screen unlock'
  'libnotify: desktop notification helpers'
  'pipewire: notification and timer sound playback'
  'xdg-utils: opening folders, trash, and default apps'
  'colord: ICC color profile management'
)
provides=("${_pkgname}=${pkgver%%.custom.*}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

source_x86_64=(
  "${_pkgname}-${_tag}-${CARCH}.tar.gz::${url}/releases/download/${_tag}/${_pkgname}-${_tag}-${CARCH}.tar.gz"
)
sha256sums_x86_64=('f18e182bdbf9763f3e14aa0abe94a465f1bda51fffbfcda52d9b9ebacf2066ee')

package() {
  local dir="${srcdir}/${_pkgname}-${_tag}-${CARCH}"

  install -Dm755 "${dir}/amane" "${pkgdir}/usr/bin/amane"
  install -Dm755 "${dir}/amane-shell" "${pkgdir}/usr/bin/amane-shell"

  install -Dm644 "${dir}/shaders/liquid.wgsl" \
    "${pkgdir}/usr/share/${_pkgname}/shaders/liquid.wgsl"
  install -Dm644 "${dir}/cava.conf" \
    "${pkgdir}/usr/share/${_pkgname}/cava.conf"

  install -Dm644 "${dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
