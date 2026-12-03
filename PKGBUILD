# Maintainer: devolutionsinfra https://devolutions.net/
pkgname=remote-desktop-manager-em
pkgver=2026.2.2.4
pkgrel=1
pkgdesc="Devolutions Remote Desktop Manager centralizes all remote connections on a single platform that is securely shared between users and across the entire team. (Extended maintenance / LTS channel)"
arch=('x86_64')
url="https://remotedesktopmanager.com/"
license=('Proprietary')
groups=()
depends=('ca-certificates' 'libsecret' 'libudev.so=1-64' 'vte3' 'webkit2gtk-4.1' 'xorg-server-xwayland')
optdepends=('fuse3: for copying files from an RDP connection'
            'libappindicator-gtk3: for system tray icon support'
            'lsof'
            'org.freedesktop.secrets: secret storage backend'
            'xdotool: for executing typing macros'
            'openal'
            'libfido2')
conflicts=('remote-desktop-manager')
options=(!strip)
install=${pkgname}.install
source=("RemoteDesktopManager_${pkgver}_amd64.deb::https://cdn.devolutions.net/download/Linux/RDM/${pkgver}/RemoteDesktopManager_${pkgver}_amd64.deb")
sha256sums=('D00A52B0AE231F1A97FF0128D1AC604B64B7B94F14DB92A33C1E7F7566C55A87')

prepare() {
  tar -xf ${srcdir}/data.tar.xz
}

package() {
  mv "usr/" "${pkgdir}/"
  install -Dm755 "${srcdir}/bin/remotedesktopmanager" "${pkgdir}/usr/bin/remotedesktopmanager"
}
