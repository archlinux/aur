# Maintainer: Pavel Olizko <contact@nolight.dev>

pkgname=tokativ-bin
_pkgname=tokativ
pkgver=0.8.0
pkgrel=1
pkgdesc='Local dictation that types into the focused app as you speak'
arch=('x86_64' 'aarch64')
url='https://github.com/nolight132/tokativ'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'alsa-lib' 'fontconfig' 'libxkbcommon' 'vulkan-icd-loader' 'wayland')
optdepends=('vulkan-radeon: Vulkan driver for AMD GPUs'
            'vulkan-intel: Vulkan driver for Intel GPUs'
            'nvidia-utils: Vulkan driver for NVIDIA GPUs'
            'pipewire-alsa: microphone input through PipeWire'
            'pulseaudio-alsa: microphone input through PulseAudio')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${url}/archive/refs/tags/v${pkgver}/${_pkgname}-${pkgver}.tar.gz")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/tokativ-v${pkgver}-x86_64-unknown-linux-gnu")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/tokativ-v${pkgver}-aarch64-unknown-linux-gnu")
sha256sums=('ca952557a74a2c868a93e82829d881addcd435a82f47da5eddf84025c1984c08')
sha256sums_x86_64=('d979b2373e9ec1501a347d7e96876e2cd779f4bc19d16431eb6663d642e55a33')
sha256sums_aarch64=('03bcba0ed2579085fcc105561cefe7942821fe67ee8b9c2cd5015673e04c8268')

package() {
  cd "${_pkgname}-${pkgver}"

  install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 assets/linux/tokativ.desktop \
    "${pkgdir}/usr/share/applications/tokativ.desktop"

  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
  install -Dm644 assets/fonts/LICENSE.txt \
    "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.Inter"
  install -Dm644 assets/silero/LICENSE \
    "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.silero-vad"
  install -Dm644 assets/icons/LICENSE \
    "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.lucide"
  install -Dm644 assets/emoji/LICENSE \
    "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.Unicode"
}
