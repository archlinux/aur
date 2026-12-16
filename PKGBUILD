# Maintainer: Lorenzo Golluscio <149246609+luoshuu@users.noreply.github.com>

pkgname=drmcru-bin
_pkgname=drmcru
pkgver=0.2.0
pkgrel=2
pkgdesc="Linux DRM/KMS custom resolution and EDID override utility"
arch=('x86_64')
url="https://github.com/luoshuu/drmcru"
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'gcc-libs'
  'fontconfig'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'vulkan-icd-loader'
  'hicolor-icon-theme'
)
provides=("drmcru=${pkgver}")
conflicts=('drmcru')
optdepends=(
  'vulkan-driver: hardware-accelerated GPUI desktop GUI (falls back to TUI without Vulkan)'
  'xdg-desktop-portal: native file picker dialogs for EDID import and export'
  'hyprland: live mode discovery, switching, and verification'
  'polkit: pkexec authentication for automatic Apply/Uninstall'
  'mkinitcpio: initramfs integration for automatic Apply/Uninstall'
  'limine: supported bootloader for automatic Apply/Uninstall'
  'limine-mkinitcpio: supported Limine integration for automatic Apply/Uninstall'
  'binutils: inspect UKI command lines before automatic Apply/Uninstall'
)
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}.desktop::${url}/releases/download/v${pkgver}/${_pkgname}.desktop"
  "${_pkgname}-${pkgver}-${pkgrel}.svg::${url}/releases/download/v${pkgver}/${_pkgname}.svg"
)
source_x86_64=(
  "${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu"
)
sha256sums=(
  '51b98717e46fcd1e4f2256c5dbec337a4d6981a820b93b06700a5636ecb64b9a'
  '719dcf3690a2d924f246dfab9c4f2b79cd9331500abc771e302cef6e91f62d2f'
)
sha256sums_x86_64=('445f26451ea18efd41079a7a2bfc2801eb7a7bb046de029e35add6c71bcf6bdd')

package() {
  install -Dm755 "${srcdir}/${_pkgname}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${srcdir}/${_pkgname}-${pkgver}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${srcdir}/${_pkgname}-${pkgver}-${pkgrel}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
}
