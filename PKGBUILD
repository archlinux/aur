# Maintainer: Ravel Contributors <https://ravelbrowser.com>
#
# Prebuilt Arch Linux package for Ravel (no Ladybird compile). Installs the ready-made
# Arch release archive published on GitHub Releases directly into /usr.
#
# Local test against a built .pkg.tar.zst:
#   Override source_x86_64 with file:///abs/path/to/<asset> (keeping the sha256) and run makepkg -si.

pkgname=ravel-browser-bin
_release_ver=0.1.0-nightly.13
pkgver=0.1.0nightly.13
pkgrel=1
pkgdesc="Web browser composed for Linux, built on the independent Ladybird engine (prebuilt)"
arch=('x86_64')
url="https://ravelbrowser.com"
license=('BSD-2-Clause' 'OFL-1.1')
provides=('ravel-browser')
# Both Ravel and the unrelated GNOME viewer (AUR ravel-bin / ravel-git, which provide ravel)
# install /usr/bin/ravel, as did Ravel's own earlier manual/source packages named ravel.
conflicts=('ravel-browser' 'ravel')
depends=(
  'fontconfig'
  'hicolor-icon-theme'
  'libdrm'
  'libgl'
  'libpipewire'
  'libpulse'
  'libva'
  'libxkbcommon'
  'openssl'
  'qt6-base'
  'qt6-declarative'
  'qt6-svg'
  'qt6-wayland'
  'ttf-liberation'
  'vulkan-icd-loader'
  'wayland'
  'xcb-util-wm'
)
optdepends=(
  '1password-cli: 1Password password autofill'
  'libsecret: Secret Service password autofill'
  'pass: pass password autofill'
  'mpv: "Play in mpv" page action'
)
options=('!strip' '!debug')
_asset="ravel-browser-bin-0.1.0-nightly.13-x86_64.pkg.tar.zst"
source_x86_64=("${_asset}::https://github.com/TheAirick/ravel/releases/download/v${_release_ver}/${_asset}")
noextract=("${_asset}")
# Updated for each published GitHub Release via scripts/aur-update.sh.
sha256sums_x86_64=('a88a2961263f5e97cfcc1f7d8df8306636cc713b767f49399fa6da0b0c64ca66')

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
  local old_lic
  for old_lic in ravel ravel-browser; do
    if [ -d "${pkgdir}/usr/share/licenses/${old_lic}" ] && [ ! -e "${pkgdir}/usr/share/licenses/${pkgname}" ]; then
      mv "${pkgdir}/usr/share/licenses/${old_lic}" "${pkgdir}/usr/share/licenses/${pkgname}"
      break
    fi
  done
}
