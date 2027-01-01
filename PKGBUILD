# Maintainer: pinoybear <puchika at gmail dot com>

pkgname=openpets-bin
_pkgname=openpets
pkgver=5.0.0
pkgrel=1
pkgdesc="Local-first desktop companion with animated pets, plugin SDK and coding-agent integrations"
arch=('x86_64')
url="https://openpets.dev"
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'hicolor-icon-theme' 'libnotify' 'libsecret'
         'libx11' 'libxcb' 'libxkbcommon' 'libxss' 'libxtst' 'mesa' 'nss' 'pango'
         'systemd-libs' 'util-linux-libs' 'xdg-utils')
optdepends=('nodejs: coding-agent integrations (MCP server and hooks)'
            'gnome-shell-extension-appindicator: tray icon on GNOME')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
install=${pkgname}.install
source=("https://github.com/OpenPetsHQ/openpets/releases/download/v${pkgver}/OpenPets-${pkgver}-linux-amd64.deb"
        "LICENSE-${pkgver}::https://github.com/OpenPetsHQ/openpets/raw/v${pkgver}/LICENSE")
sha256sums=('46dba3db32fc0709565c61384a7e0ec9af7c8cd7c0e1230a87476cc7cff3a7be'
            'ff1965c8f5bdebfb28f63b208ee8e0fa381ae5e9be4146e12206bf3eeeeb72ed')

package() {
  bsdtar -xf data.tar.xz -C "${pkgdir}" --exclude='./usr/share/doc'

  # Same launcher link the upstream .deb creates
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/OpenPets/openpets "${pkgdir}/usr/bin/${_pkgname}"

  # Arch has unprivileged user namespaces, so no setuid sandbox (matches upstream postinst)
  chmod 0755 "${pkgdir}/opt/OpenPets/chrome-sandbox"

  # Stray VCS metadata shipped inside a bundled plugin
  rm -rf "${pkgdir}/opt/OpenPets/resources/plugins/official/openpets.system-resources/.git"

  # Window class is open-pets-desktop, not OpenPets; fixes taskbar/icon grouping
  sed -i 's/^StartupWMClass=OpenPets$/StartupWMClass=open-pets-desktop/' \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # Upstream only ships a 1024x1024 icon, a size hicolor-icon-theme doesn't index
  install -d "${pkgdir}/usr/share/pixmaps"
  mv "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/${_pkgname}.png" "${pkgdir}/usr/share/pixmaps/"
  rm -r "${pkgdir}/usr/share/icons"

  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Upstream has shipped group-writable directories before
  find "${pkgdir}" -type d -exec chmod 755 {} +
}
