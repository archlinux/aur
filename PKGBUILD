
pkgname=hyprlayer-desktop-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Hyprlayer desktop app for spec-driven development with coding agents"
arch=('x86_64')
url="https://www.hyprlayer.dev"
license=('LicenseRef-proprietary')
depends=('glibc' 'libgcc' 'zlib' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'vulkan-icd-loader'
         'git' 'hicolor-icon-theme')
optdepends=('claude-code: run Claude Code agent sessions in-app'
            'nodejs: runtime for agent CLIs installed through npm')
# The stable and rc packages are the two AUR channels: installing one replaces the other.
provides=('hyprlayer-desktop')
conflicts=('hyprlayer-desktop')
options=('!strip' '!debug' '!emptydirs')
_version=0.10.0
_deb=hyprlayer-desktop_0.10.0_amd64.deb
source=("${_deb}::https://github.com/BrightBlock/hyprlayer-app/releases/download/v${_version}/${_deb}")
sha256sums=('b095f80b995c2bbf3368236d8f7dd4c8ac572f1ab202476a5ef62fe9b61e78ab')
noextract=("${_deb}")

package() {
  local _unpack="${srcdir}/deb"
  rm -rf "${_unpack}"
  install -d "${_unpack}"
  bsdtar -xf "${srcdir}/${_deb}" -C "${_unpack}"
  bsdtar -xpf "${_unpack}"/data.tar* -C "${pkgdir}"

  # The app reads the installed package as its update channel: it offers `paru -Syu` and the switch command.
  echo aur > "${pkgdir}/usr/lib/hyprlayer-desktop/install-source"
}
