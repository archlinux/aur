# Maintainer: Wavecode <dev at wavecode dot hr>
# Generated for CoderView 1.3.0 by scripts/arch-pkgbuild.ts in the desktop repository.
# Build and install: makepkg -si -p <this file>
pkgname=coderview-bin
pkgver=1.3.0
pkgrel=1
_tag=v1.3.0
pkgdesc='Desktop coding assistant with private screen capture and bring-your-own-key AI'
arch=('x86_64')
url='https://coderview.app'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3' 'libcups' 'libgcc'
  'libsecret' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'xdg-utils'
)
optdepends=(
  'pipewire-audio: record and play back system output audio'
  'xdg-desktop-portal-kde: screen capture and global shortcuts on KDE Plasma Wayland'
  'kwallet: remember API keys on KDE Plasma'
  'gnome-keyring: remember API keys on other desktops'
)
provides=('coderview')
conflicts=('coderview')
options=('!strip' '!debug')
source=("CoderView-${pkgver}-linux-x64.deb::https://coderview.app/download/${_tag}/linux-x64-deb")
sha256sums=('b49f4782028bb9c0c95d84b766b37196b58c2fdba332c8fab8e776479a749e99')

package() {
  bsdtar -xpf data.tar.* -C "$pkgdir" --exclude ./usr/share/doc
  # Arch kernels allow unprivileged user namespaces, so Chromium's sandbox needs no setuid helper.
  chmod 0755 "$pkgdir/opt/CoderView/chrome-sandbox"
  install -d "$pkgdir/usr/bin"
  ln -s /opt/CoderView/coderview "$pkgdir/usr/bin/coderview"
}
