# Maintainer: Adiker (https://aur.archlinux.org/account/Adiker)
# Repackage the complete, prebuilt GitHub release; no local compilation.
pkgname=epic-games-launcher-proton-bin
pkgver=0.133.0
pkgrel=1
# GitHub release revision is independent of AUR packaging-only revisions.
_release=1
pkgdesc='Native Epic Games Launcher Preview with per-game Proton selection'
arch=('x86_64')
url='https://github.com/Adiker/egl-arch'
license=('MIT' 'LicenseRef-Proprietary')
depends=(
  'bash' 'cairo' 'coreutils' 'dbus' 'dconf' 'gawk' 'gdk-pixbuf2' 'glib2'
  'glibc' 'gtk3' 'gtk4' 'hicolor-icon-theme' 'libadwaita'
  'libayatana-appindicator' 'libelf' 'libgcc' 'libnotify' 'libsoup3' 'libstdc++'
  'python-gobject' 'libx11' 'systemd' 'util-linux' 'webkit2gtk-4.1' 'xdg-utils'
)
provides=("epic-games-launcher=$pkgver")
conflicts=('epic-games-launcher' 'epic-games-launcher-bin')
# Preserve the tested release's binaries and debug information.
options=('!strip' '!debug')
# A distinct download name avoids reusing an older locally built package.
_archive="egl-arch-release-${pkgver}-${_release}-${CARCH}.tar.zst"
source=("${_archive}::https://github.com/Adiker/egl-arch/releases/download/v${pkgver}-${_release}/${pkgname}-${pkgver}-${_release}-${CARCH}.pkg.tar.zst")
noextract=("${_archive}")
sha256sums=('89c8d7d29a1524a9497bc6cdc834cc6d0bf828988eef970c173b4b46b4b13627')

package() {
  # Copy only the payload; makepkg generates fresh package metadata itself.
  bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" opt usr
}
