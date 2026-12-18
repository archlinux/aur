# Maintainer: Pavel Olizko <contact@nolight.dev>

# Rendered on every stable release from packaging/aur/sonora-bin/PKGBUILD in github.com/sonorahq/sonora by
# its release workflow, which overwrites any change made in the AUR repository.

pkgname=sonora-bin
_pkgname=sonora
pkgver=0.55.0
pkgrel=1
pkgdesc='A native, familiar music streaming client'
arch=('x86_64' 'aarch64')
url='https://github.com/sonorahq/sonora'
license=('GPL-3.0-or-later')
depends=('glibc' 'alsa-lib' 'dbus' 'fontconfig' 'hicolor-icon-theme' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('vulkan-radeon: Vulkan driver for AMD GPUs'
            'vulkan-intel: Vulkan driver for Intel GPUs'
            'nvidia-utils: Vulkan driver for NVIDIA GPUs'
            'pipewire-alsa: audio output through PipeWire'
            'pulseaudio-alsa: audio output through PulseAudio'
            'webkit2gtk-4.1: sign in to YouTube Music through a browser window')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${url}/archive/refs/tags/v${pkgver}/${_pkgname}-${pkgver}.tar.gz")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/sonora-v${pkgver}-x86_64-unknown-linux-gnu")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/sonora-v${pkgver}-aarch64-unknown-linux-gnu")
sha256sums=('81b7bba542a39361bebde58546ba02f6f1b95d2052db5b53fc12c783d50ef2a5')
sha256sums_x86_64=('17ea5d08969b5eaae1161883f349bddf57da7d27fb2949123b138cce9a8dfe7d')
sha256sums_aarch64=('005dc6c9d7039fa4c37c61973fdfbe5591d490ae3973f007ef987224b4590388')

package() {
  cd "${_pkgname}-${pkgver}"

  install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"

  # The executable prints its own completion scripts, so they always match its commands.
  local shell
  for shell in bash zsh fish; do
    "${pkgdir}/usr/bin/${_pkgname}" completions "${shell}" > "${srcdir}/completion.${shell}"
  done
  install -Dm644 "${srcdir}/completion.bash" \
    "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
  install -Dm644 "${srcdir}/completion.zsh" \
    "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
  install -Dm644 "${srcdir}/completion.fish" \
    "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"

  install -Dm644 assets/linux/sonora.desktop \
    "${pkgdir}/usr/share/applications/sonora.desktop"
  install -Dm644 assets/linux/sonora.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/sonora.svg"

  for icon in assets/linux/icons/hicolor/*/apps/sonora.png; do
    local size
    size=$(basename "$(dirname "$(dirname "${icon}")")")
    install -Dm644 "${icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/sonora.png"
  done

  bash scripts/install-licenses.sh "${pkgdir}/usr/share/licenses/${_pkgname}"
}
