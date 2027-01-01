# Maintainer: robertfoster

pkgname=mandara-bin
_pkgname="${pkgname%-bin}"
_appid=org.mandara.studio
# renovate: datasource=github-releases depName=theHamdiz/mandara
pkgver=0.88.1
pkgrel=1
pkgdesc="GPU-accelerated, design-first Wayland desktop shell for MangoWM, Niri and Hyprland (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/theHamdiz/mandara"
license=(GPL-3.0-or-later)
# only glibc/libgcc are DT_NEEDED; the rest are dlopen'd at runtime
depends=(
  fontconfig
  freetype2
  glibc
  hicolor-icon-theme
  libgcc
  libxkbcommon
  pam
  vulkan-icd-loader
  wayland
)
optdepends=(
  'xdg-desktop-portal: open links and follow the system appearance'
  'pipewire-pulse: sound controls, per-app volume and the visualizer'
  'noto-fonts: Arabic and fallback glyphs'
  'inter-font: the default interface font'
  'greetd: Mandara Login as your login manager'
  'accountsservice: Studio user management'
  'udisks2: the Drives panel'
  'upower: battery details'
  'power-profiles-daemon: power profiles'
  'geoclue: location for weather and prayer times'
  'networkmanager: the Network panel'
  'sound-theme-freedesktop: shell sounds'
  'ffmpeg: play MP4 and VP9 video wallpapers'
  "skwir: Mandara's Files app"
)
provides=("${_pkgname}" "${_pkgname}-shell")
conflicts=("${_pkgname}" "${_pkgname}-shell" "${_pkgname}-shell-git")
backup=("etc/pam.d/${_pkgname}-lock")
options=(!strip !debug)
# The shell, then its companions: it looks for them only beside its own binary
source_x86_64=(
  "${url}/releases/download/v${pkgver}/mandara-${pkgver}-x86_64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-agent-${pkgver}-x86_64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-wallgen-${pkgver}-x86_64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-boot-look-${pkgver}-x86_64-linux-gnu.tar.zst"
)
source_aarch64=(
  "${url}/releases/download/v${pkgver}/mandara-${pkgver}-aarch64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-agent-${pkgver}-aarch64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-wallgen-${pkgver}-aarch64-linux-gnu.tar.zst"
  "${url}/releases/download/v${pkgver}/mandara-boot-look-${pkgver}-aarch64-linux-gnu.tar.zst"
)
sha256sums_x86_64=('3aabc32fbe847eca4baabb4d2d4b016fd94b263d95b8b8988a68067126e39162'
                   '6f482916f21caf3d243c320485a7133c0a062e9eb37839db0afe1811353fc453'
                   'cd0e7e25912f04b11e971f0a3990ef58a3d7179293aad1f209bcbbd313af6faf'
                   '8e3a8d5c292ff2f8177ebcc086a87329419f82a1666024b7a3bacf0a4e425746')
sha256sums_aarch64=('95dc6a724bf7e7e86242e908e01569d6439acf7d8d30bfe3853ef55c161b85c9'
                    'af0c6aec57ad6d9fa7772aa11557cfe7a93ad28798988f3e581dfe527eb6a27b'
                    '86624f30b319a2cab77fcad74f025ca9ae8d5657e0178bbe372894fb61fa1355'
                    '51142576ee20898b66c0fd1e9d30a521167f41b89230be012713f5bcb8efaea2')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-linux-gnu"

  install -Dm755 "bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "share/applications/${_appid}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm644 "share/icons/hicolor/scalable/apps/${_appid}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  install -Dm644 "share/pam.d/${_pkgname}-lock" "${pkgdir}/etc/pam.d/${_pkgname}-lock"
  # brings back the previous login screen when the package is removed
  install -Dm644 -t "${pkgdir}/usr/share/libalpm/hooks" \
    "share/libalpm/hooks/${_pkgname}-login.hook"

  # language packs, looked up under share/mandara/locales/<version>/
  install -d "${pkgdir}/usr/share/${_pkgname}"
  cp -R --no-preserve=ownership "share/${_pkgname}/locales" "${pkgdir}/usr/share/${_pkgname}/"

  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md PLUGINS.md
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE.md COPYRIGHT.md

  local _companion
  for _companion in agent wallgen boot-look; do
    install -Dm755 -t "${pkgdir}/usr/bin" \
      "${srcdir}/${_pkgname}-${_companion}-${pkgver}-${CARCH}-linux-gnu/bin/${_pkgname}-${_companion}"
  done
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    "${srcdir}/${_pkgname}-agent-${pkgver}-${CARCH}-linux-gnu/licenses/gemma.LICENSE"
}
