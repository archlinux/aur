
pkgname=hyprlayer-desktop-rc-bin
pkgver=0.11.0rc2.1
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
_version=0.11.0-rc.2.1
_deb=hyprlayer-desktop_0.11.0-rc.2.1_amd64.deb
source=("${_deb}::https://github.com/BrightBlock/hyprlayer-app/releases/download/v${_version}/${_deb}")
sha256sums=('590fe54c5d7698f6ef6c670f77c5af1dc410a2df3bdcade9e8cc303ec2c98284')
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
