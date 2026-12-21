# Maintainer: Juan Francisco Miranda Aguilar <developer@kev314.dev>

# This PKGBUILD repackages Microsoft's official Debian package for Arch.
# Only the .deb's file payload (data.tar.xz) is used: its embedded install
# scripts do Debian/Ubuntu-specific work (apt repository registration and
# an AppArmor exception for Ubuntu's user namespace restriction), so none
# of that is reproduced here.

pkgname=freehand-desktop-bin
_pkgname=freehand-desktop
pkgver=0.1.6
pkgrel=1
pkgdesc="Official FreeHand AI desktop app from Microsoft"
arch=('x86_64')
url="https://github.com/microsoft/freehand"
license=('MIT')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")

depends=('alsa-lib'
         'at-spi2-core'
         'bubblewrap'
         'cairo'
         'dbus'
         'expat'
         'gcc-libs'
         'glib2'
         'glibc'
         'gtk3'
         'hicolor-icon-theme'
         'libcap-ng'
         'libcups'
         'libdrm'
         'libnotify'
         'libpipewire'
         'libseccomp'
         'libsecret'
         'libx11'
         'libxcb'
         'libxcomposite'
         'libxdamage'
         'libxext'
         'libxfixes'
         'libxkbcommon'
         'libxrandr'
         'libxtst'
         'mesa'
         'nspr'
         'nss'
         'pango'
         'socat'
         'systemd-libs'
         'util-linux-libs'
         'virtiofsd'
         'xdg-desktop-portal'
         'xdg-utils')

optdepends=('gnome-keyring: credential storage via Secret Service (GNOME)'
            'kwallet: credential storage (KDE Plasma)'
            'libayatana-appindicator: system tray icon'
            'openssh: system SSH client for remote sessions'
            'xdg-desktop-portal-gtk: portal backend for GTK desktops'
            'xdg-desktop-portal-kde: portal backend for KDE Plasma')

options=('!strip' '!debug')

source=("LICENSE-$pkgver::https://raw.githubusercontent.com/microsoft/freehand/v$pkgver/LICENSE")
sha256sums=('7df20dcdf9197e9945c14858d41c60f11b52b93e5b69e2b63416b874d598d322')
source_x86_64=("$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_amd64.deb")
sha256sums_x86_64=('e9d66b27428a633c8f01f8656067b5da391be6b74efc581910f4dcd134557a79')

package() {
  bsdtar -xf "$srcdir/${_pkgname}_${pkgver}_amd64.deb" -C "$srcdir" data.tar.xz
  bsdtar -xf "$srcdir/data.tar.xz" -C "$pkgdir"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/Freehand/freehand-desktop "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
