# Based on the classicube-git package (https://aur.archlinux.org/packages/classicube-git)

_pkgname=ClassiClient
pkgname=classiclient
pkgver=1.1.1
pkgrel=2
pkgdesc="A fully free and open source Minecraft Classic-compatible CPE client made in C, with an emphasis on community and freedom."
arch=('x86_64')
url="https://classiclient.hs.vc/"
license=('BSD-3-Clause') # Main ClassiCube license
license+=('CC0-1.0') # Some function licenses (these are actually ambiguous public domain)
license+=('FTL') # Bundled FreeType license
license+=('MIT') # bundled BearSSL license
depends=('glibc' 'libx11' 'libxi' 'libglvnd' 'curl' 'openal')
makedepends=('git')
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/Hayden1204/${_pkgname}/archive/${pkgver}.tar.gz"
        ClassiClientLauncher)
sha256sums=('ef45bc86e5e94ecb4d99763e9326fa11e848c8fd13b1a67891d82c5913132652'
            '3d7cea573a859a422df8c5b77c279acc2d61a303b782043c75717ce8be80f973')

prepare() {
  cd "${_pkgname}-${pkgver}"

  ## TODO: Upstream most of these changes by 1.4.1

  # Don't override external/makepkg compile flags
  sed -i -e 's/CFLAGS  :=/CFLAGS ?=/' -e 's/LDFLAGS :=/LDFLAGS ?=/' misc/makefiles/linux.mk
  sed -i -e 's/CFLAGS += -pipe/#CFLAGS += -pipe/' -e 's/CFLAGS  += -g/#CFLAGS  += -g/' misc/makefiles/common_config.mk

  # Fix up the upstream desktop file
  sed -i -e 's/net.classicube.flatpak.client/ClassiClient/g' \
     -e 's/ClassiClientLauncher/ClassiClientLauncher %u/' misc/flatpak/net.classicube.flatpak.client.desktop
}

build() {
  make -C "${_pkgname}-${pkgver}"
}

package() {
  cd "${_pkgname}-${pkgver}"

  install -Dm755 ClassiCube "${pkgdir}/usr/bin/ClassiClient"
  install -Dm644 license.txt "${pkgdir}/usr/share/licenses/${pkgname}/license.txt"
  install -Dm644 misc/CCicon.png "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 misc/flatpak/net.classicube.flatpak.client.desktop "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # TODO: Add XDG awareness to ClassiCube by 1.4.1 (which would remove the need for the wrapper)
  install -Dm755 ../ClassiClientLauncher "$pkgdir/usr/bin/ClassiClientLauncher"
}
