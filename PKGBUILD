
pkgname=hyprlayer-desktop-rc-bin
pkgver=0.10.0rc3.2
pkgrel=1
pkgdesc="Hyprlayer desktop app, release candidates and stable releases"
arch=('x86_64')
url="https://www.hyprlayer.dev"
license=('LicenseRef-proprietary')
depends=('glibc' 'libgcc' 'zlib' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'vulkan-icd-loader'
         'git' 'hicolor-icon-theme')
optdepends=('claude-code: run Claude Code agent sessions in-app'
            'nodejs: runtime for agent CLIs installed through npm')
# The stable and rc packages are the two AUR channels: installing one replaces the other.
provides=('hyprlayer-desktop' 'hyprlayer-desktop-bin')
conflicts=('hyprlayer-desktop' 'hyprlayer-desktop-bin')
options=('!strip' '!debug' '!emptydirs')
_version=0.10.0-rc.3.2
_deb=hyprlayer-desktop_0.10.0-rc.3.2_amd64.deb
source=("${_deb}::https://github.com/BrightBlock/hyprlayer-app/releases/download/v${_version}/${_deb}")
sha256sums=('09ed68e3af003edd2494b9b2b76fe189de1c8f8e22040b5340509eebbb77c4eb')
noextract=("${_deb}")

package() {
  local _unpack="${srcdir}/deb"
  rm -rf "${_unpack}"
  install -d "${_unpack}"
  bsdtar -xf "${srcdir}/${_deb}" -C "${_unpack}"
  bsdtar -xpf "${_unpack}"/data.tar* -C "${pkgdir}"

  # The app reads the installed package as its update channel: it offers `paru -Syu` and the switch command.
  echo aur-rc > "${pkgdir}/usr/lib/hyprlayer-desktop/install-source"
}
