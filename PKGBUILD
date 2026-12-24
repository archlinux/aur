# Maintainer: robertfoster

pkgname=tern-bin
_pkgname=tern
_appid=so.stencil.tern
# renovate: datasource=github-releases depName=stencil-hq/tern
pkgver=1.0.4
pkgrel=1
pkgdesc="GPU-rendered multiplexing terminal with persistent sessions, native file, git and browser blocks (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/stencil-hq/tern"
license=(MIT)
depends=(
  glibc
  hicolor-icon-theme
  libgcc
  libglvnd
  libstdc++
  libxkbcommon
  wayland
)
optdepends=(
  'vulkan-icd-loader: Vulkan rendering'
  'libpulse: audio playback and recording'
  'libpipewire: screen sharing on Wayland'
  'libxkbcommon-x11: X11 support'
  'wpewebkit: browser blocks'
  'webkit2gtk-4.1: browser blocks (fallback engine)'
)
# The AUR's tern (PostgreSQL migrations) is unrelated but also owns /usr/bin/tern
conflicts=("${_pkgname}")
options=(!strip !debug)
source_x86_64=("${url}/releases/download/v${pkgver}/Tern-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/Tern-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('a6196f84c3afc6de8edcef91eff8fe42ba6c2617cad81e2913e565900c3d497e')
sha256sums_aarch64=('6808ecee43d1a0122f70de3c92b0585a8c4a0cf6050ffba491d76c48ca0dbcc4')

package() {
  local _bin="${srcdir}/${_pkgname}/${_pkgname}"
  local _home="${srcdir}/register-home"

  install -Dm755 "${_bin}" "${pkgdir}/usr/bin/${_pkgname}"

  # The tarball has no desktop files or icons: the binary writes them itself,
  # here into a throwaway home.
  rm -rf "${_home}"
  mkdir -p "${_home}/run"
  env -i PATH=/usr/bin HOME="${_home}" XDG_DATA_HOME="${_home}/share" \
    XDG_CONFIG_HOME="${_home}/config" XDG_CACHE_HOME="${_home}/cache" \
    XDG_RUNTIME_DIR="${_home}/run" TERN_CONFIG_DIR="${_home}/tern" \
    "${_bin}" register

  # Never claim folders: with no default file manager set, Tern would open them all
  sed -i -e "s|${_bin}|/usr/bin/${_pkgname}|g" -e 's|inode/directory;||' \
    "${_home}/share/applications/${_appid}"*.desktop \
    "${_home}/share/xfce4/helpers/${_appid}.desktop"

  install -Dm644 -t "${pkgdir}/usr/share/applications" \
    "${_home}/share/applications/${_appid}"*.desktop
  install -Dm644 -t "${pkgdir}/usr/share/xfce4/helpers" \
    "${_home}/share/xfce4/helpers/${_appid}.desktop"

  local _size
  for _size in 16 32 48 64 128 256 512; do
    install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps" \
      "${_home}/share/icons/hicolor/${_size}x${_size}/apps/${_appid}.png"
  done

  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    "${srcdir}/${_pkgname}/LICENSE" "${srcdir}/${_pkgname}/THIRD-PARTY-NOTICES.txt"
}
