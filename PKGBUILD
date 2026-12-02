# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=savesync-desktop-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Cloud saves for Steam, Switch emulators, recomps and repacks, with a history on your own SaveSync server (upstream binary)"
arch=('x86_64')
url="https://github.com/savesync-app/savesync-desktop"
license=('MIT')
# The window is drawn with Rune, which opens fontconfig, the Vulkan loader,
# wayland and libxkbcommon by name. vulkan-driver: the loader alone draws nothing.
depends=('gcc-libs' 'glibc' 'fontconfig' 'hicolor-icon-theme' 'libxkbcommon' 'vulkan-driver'
         'vulkan-icd-loader' 'wayland')
# The app installs its Decky plugin with pkexec, which asks for the password.
optdepends=('polkit: install the SaveSync plugin for Decky Loader from the app')
provides=('savesync-desktop')
conflicts=('savesync-desktop')
options=('!debug')
# Upstream's release workflow builds this tarball: the program, its desktop
# entry, icon and license, as a usr tree in one folder.
_tarball="SaveSync-linux-x64.tar.gz"
source=("savesync-desktop-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_tarball}")
noextract=("savesync-desktop-${pkgver}-x86_64.tar.gz")
sha256sums=('ea85adf4f3c64ba1dbe420a7424d38ced6ba9f67a5277e4923ef364d7ff375c8')

package() {
  # extracted here and not by makepkg, so the files keep the root owner
  # the tarball gives them
  bsdtar -xpf "$srcdir/savesync-desktop-${pkgver}-x86_64.tar.gz" -C "$pkgdir" --strip-components 1
  mv "$pkgdir/usr/share/licenses/savesync-desktop" "$pkgdir/usr/share/licenses/$pkgname"
}
