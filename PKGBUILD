# Maintainer: robertfoster

pkgname=mandara-bin
_pkgname="${pkgname%-bin}"
_appid=org.mandara.studio
# renovate: datasource=github-releases depName=theHamdiz/mandara
pkgver=0.91.0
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
sha256sums_x86_64=('7f146144c71496d92d82ab753da2c20ed0aecf9723065acd86827e4d75911019'
                   '8590606c0e9fdcee65e433266ef275d4dfdc751772c199c83806aea558cfd92b'
                   'c356cb37adbfa152978b0a93b499cebbdc107f7c17f71745a899f0c2b714b7fe'
                   'c663174e7f5694279839b670eead39d7625e450470add5a764cc8488712cd7a8')
sha256sums_aarch64=('7f018470fa4219ebee62efc0df26efa9d308dd941299b04a4ed6368c7ee69cab'
                    '68d1e6874702c357eeb8d0848b821a920088d58d79fe72121b019c6e76228282'
                    '36abbb2f8f07855e7d013cc5cc591a0f664555df266837f504f983ec24f1c19c'
                    'bf83981ffdc02dac012ca4e3d10000c5cbcb7f05897917af4c879207f8c1c05b')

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
