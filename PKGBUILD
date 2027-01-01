# Maintainer: robertfoster

pkgname=mandara-bin
_pkgname="${pkgname%-bin}"
_appid=org.mandara.studio
# renovate: datasource=github-releases depName=theHamdiz/mandara
pkgver=0.86.0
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
sha256sums_x86_64=('f2c453f948ca0724843d35095ded140dfbe40841630dfc0f51c9c162a50875fe'
                   '82d1ece378a4929dd9f34bbbb185c511e13bde0e4f4ac7102dc88707cfb3256d'
                   '8a4816a5b94405ed6db95908ffdf58862ae9f1af30ffbdfe218904ed379e81f0'
                   'eb367bf9f2466c6df86f7f31c0cee051a687e7b74c96b612364c03ca08693f03')
sha256sums_aarch64=('d90114601d99a6e26c8ade106f4a4c8b7e91eee798fa335dbffcf43d78f480d6'
                    '25397a63f1899033a85a16622efe1f6a1820ceef49bfe29ce0b881a141150c27'
                    '7bb394ea82cf62d09d1ccac3baf797e6830a9f7679a1f2f80fe771d59af8fe87'
                    '1a8d7d6302f6c410f2c900808bfbe2596a161c1f8375c75674d18e924299ccf0')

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
