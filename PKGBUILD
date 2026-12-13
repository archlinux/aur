# Maintainer: czyt <czytcn@gmail.com>

pkgname=mole-cli-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Deep clean and optimize your Linux desktop (CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/tw93/Mole"
license=('GPL-3.0-only')
depends=('bash' 'coreutils' 'findutils' 'gawk' 'grep' 'procps-ng' 'sed')
optdepends=(
  'sudo: system-wide cleanup and purge steps'
  'pacman-contrib: paccache-based package cache cleaning'
  'desktop-file-utils: refresh the desktop database after a cleanup'
  'flatpak: flatpak cleanup'
  'docker: container cleanup'
  'podman: container cleanup'
)
provides=('mole-cli')
conflicts=('mole-cli')
options=('!strip' '!debug')

_tarball_x86_64="mole-${pkgver}-linux-x86_64.tar.gz"
_tarball_aarch64="mole-${pkgver}-linux-aarch64.tar.gz"
source_x86_64=("${_tarball_x86_64}::${url}/releases/download/V${pkgver}-linux/${_tarball_x86_64}")
source_aarch64=("${_tarball_aarch64}::${url}/releases/download/V${pkgver}-linux/${_tarball_aarch64}")
sha256sums_x86_64=('dada3fc20d706bd1cd6a45f644390bc1f6d704af7e6fe460722b9fee50f3f5d6')
sha256sums_aarch64=('b3f8f406e9c2f4b399aafb36532b2cc1a846b9aab4ed25ba2e9e6502c7a631f6')

package() {
  local _srcdir="${srcdir}/mole-${pkgver}-linux-${CARCH}"

  install -d "${pkgdir}/usr/lib/mole"
  cp -a -- "${_srcdir}/." "${pkgdir}/usr/lib/mole/"
  # The upstream installer is for self-managed ~/.local installs; the launcher
  # detects a package tree and disables self-update by itself.
  rm -f "${pkgdir}/usr/lib/mole/install.sh"

  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/mole/mole "${pkgdir}/usr/bin/mo"

  install -Dm644 "${_srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  find "${pkgdir}/usr/lib/mole" -type d -exec chmod 755 {} +
  find "${pkgdir}/usr/lib/mole" -type f -exec chmod 644 {} +
  chmod 755 "${pkgdir}/usr/lib/mole/mole" "${pkgdir}/usr/lib/mole/mo"
  chmod 755 "${pkgdir}/usr/lib/mole/bin/"*.sh "${pkgdir}/usr/lib/mole/bin/"*-go
}
