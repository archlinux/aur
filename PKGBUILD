# Maintainer: wzl <git@wzl.cc>

pkgname=nvpair-bin
pkgver=1.2.0
pkgrel=1
pkgdesc='NVIDIA Personal AI Router for local inference (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/NVIDIA/Personal-AI-Router'
license=('Apache-2.0')
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'cups' 'dbus' 'expat'
  'glib2' 'glibc' 'gtk3' 'libgcc' 'libnotify' 'libsecret' 'libx11' 'libxcb'
  'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'libxss' 'libxtst' 'mesa' 'nspr' 'nss' 'pango'
  'systemd-libs' 'util-linux-libs' 'xdg-utils'
)
optdepends=(
  'libappindicator: system tray integration'
  'ollama: local inference backend'
)
provides=("nvpair=${pkgver}")
conflicts=('nvpair')
options=('!strip')

source_x86_64=(
  "${pkgname}-${pkgver}-x86_64.deb::https://github.com/NVIDIA/Personal-AI-Router/releases/download/v${pkgver}/NVPAIR-Setup-${pkgver}-amd64.deb"
)
source_aarch64=(
  "${pkgname}-${pkgver}-aarch64.deb::https://github.com/NVIDIA/Personal-AI-Router/releases/download/v${pkgver}/NVPAIR-Setup-${pkgver}-arm64.deb"
)
sha256sums_x86_64=('4056516b92b2caee92f7b4eba980096063b3b985a0da614a1b6d690d864b4c0d')
sha256sums_aarch64=('ea74f2d7c6762770268d427e99c401503597e8a76e87c34ea5ff89e03973211b')
noextract=(
  "${pkgname}-${pkgver}-x86_64.deb"
  "${pkgname}-${pkgver}-aarch64.deb"
)

package() {
  local deb="${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"

  # The upstream package currently contains data.tar.xz.
  bsdtar -xOf "$deb" data.tar.xz | \
    bsdtar --no-same-owner -xpf - -C "$pkgdir"

  # Upstream duplicates Name as Comment, which desktop-file-validate warns about.
  sed -i '1i# Modified by nvpair-bin AUR packaging: adjusted Comment for desktop-file validation.' \
    "${pkgdir}/usr/share/applications/nvpair.desktop"
  sed -i 's/^Comment=.*/Comment=Route local AI inference across compatible computers/' \
    "${pkgdir}/usr/share/applications/nvpair.desktop"

  # The Debian postinst creates this TUI launcher. Put it under pacman's
  # ownership instead of creating an unmanaged file during installation.
  install -d "${pkgdir}/usr/bin"
  printf '%s\n' \
    '#!/bin/sh' \
    'exec /opt/PAIR/resources/cli-bin/nvpair-tui "$@"' \
    > "${pkgdir}/usr/bin/nvpair"
  chmod 0755 "${pkgdir}/usr/bin/nvpair"

  # Required by Electron when the setuid sandbox is used.
  chmod 4755 "${pkgdir}/opt/PAIR/chrome-sandbox"

  # electron-builder emitted a few mode 0666 data files.
  chmod -R go-w "$pkgdir"
  chmod 4755 "${pkgdir}/opt/PAIR/chrome-sandbox"

  install -Dm644 "${pkgdir}/opt/PAIR/resources/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/opt/PAIR/resources/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
