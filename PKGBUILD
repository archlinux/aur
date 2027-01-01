# Maintainer: robertfoster

pkgname=mandara-bin
_pkgname="${pkgname%-bin}"
_appid=org.mandara.studio
# renovate: datasource=github-releases depName=theHamdiz/mandara
pkgver=0.85.1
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
sha256sums_x86_64=('1e30ba474f680fd76d856132a5152c01ecf6d30202deac3b3e0949986a838306'
                   'b52d5f1548b7a3f98e65c7a15409da434300e35feeb220d5f7ea3cd6baf03ee1'
                   '61d211749e1e6a1babbe4a05f01355da0d724a17048c707ea0573e18c2c69c63'
                   '9f4182ebbfcfd0f5ea8a2931d1744fa696df224c125ba312dd48d39bd4f12e85')
sha256sums_aarch64=('76925524ab38734c37d611ae6d623532179773807200473f29199a0091bf24b4'
                    'f14098fe9b6afac89088733bd57ee45fb16b0308673e66fca4b101a7a1a1e803'
                    'dd34b24f44ed643ffac7085ccca1ca117dd8ce418ca08ae280f4faed5b7ee731'
                    '94bf641c069c81b4dd1fe85e7841b33e96c830ee70927b77a64f1de706333b10')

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
