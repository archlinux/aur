# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=vilauncher-bin
pkgver=2.5.5
pkgrel=1
pkgdesc="Community launcher that installs, updates and starts VIctory-based game projects, with your own game files (upstream binary)"
arch=('x86_64')
url="https://github.com/dazacode/vilauncher"
license=('GPL-3.0-or-later')
# what the binary links (readelf -d)
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'webkit2gtk-4.1')
# the launcher downloads and builds the projects with these
optdepends=('git: install and update projects'
            'cargo: build projects')
provides=('vilauncher')
conflicts=('vilauncher')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/VILauncher_${pkgver}_amd64.deb")
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=('3de71c123450aa8a5f2a89c1194f0b33ead47deba23fe7cff0fc4b49b2cbd868')

package() {
  bsdtar -xOf "$srcdir/${pkgname}-${pkgver}.deb" 'data.tar.*' \
    | bsdtar -xpf - -C "$pkgdir" ./usr

  # no icon theme reads 256x256@2, the icon in it is 256 px
  mv "$pkgdir/usr/share/icons/hicolor/256x256@2" "$pkgdir/usr/share/icons/hicolor/256x256"

  # the .deb's entry has no category, so menus file it under "Other"
  sed -i 's/^Categories=$/Categories=Game;/' "$pkgdir/usr/share/applications/VILauncher.desktop"
}
