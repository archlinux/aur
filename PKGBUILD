# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=cachy-auto-update-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="Unattended background updates for CachyOS, aware of battery, gaming and manual package management (upstream binary)"
arch=('x86_64')
url="https://github.com/LoonixTools/cachy-auto-update"
license=('GPL-3.0-or-later')
# What the binaries load, plus what the update run starts. The window and the
# tray icon are drawn with Rune, which opens fontconfig, the Vulkan loader,
# and wayland or the X11 libraries by name. vulkan-driver: the loader alone
# draws nothing.
depends=('bash' 'coreutils' 'gcc-libs' 'glibc' 'pacman' 'polkit' 'procps-ng'
         'sudo' 'systemd' 'util-linux'
         'fontconfig' 'hicolor-icon-theme' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-driver' 'vulkan-icd-loader'
         'wayland')
optdepends=('pacman-contrib: count updates ahead of time and trim the package cache'
            'paru: AUR package updates'
            'yay: AUR package updates'
            'base-devel: required to build AUR packages'
            'flatpak: Flatpak updates'
            'gearlever: AppImage updates')
provides=('cachy-auto-update')
conflicts=('cachy-auto-update')
backup=('etc/cachy-auto-update/cachy-auto-update.conf'
        'etc/logrotate.d/cachy-auto-update')
install="${pkgname}.install"
options=('!debug')
# Upstream's release workflow builds this tarball on Arch: the make install
# tree of cachy-auto-update, in one folder.
_tarball="cachy-auto-update-${pkgver}-arch-${CARCH}.tar.zst"
source=("${_tarball}::${url}/releases/download/v${pkgver}/${_tarball}")
noextract=("${_tarball}")
sha256sums=('699f7f54982ba5b7bd4897429030f52155c0fc7848fa0887b770e0af0bb0a4c8')

package() {
  # extracted here and not by makepkg, so the files keep the root owner and
  # the modes the tarball gives them (sudoers.d needs 750 and 440)
  bsdtar -xpf "$srcdir/${_tarball}" -C "$pkgdir" --strip-components 1
  mv "$pkgdir/usr/share/licenses/cachy-auto-update" "$pkgdir/usr/share/licenses/$pkgname"
}
