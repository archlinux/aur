# Maintainer: Echo J. <aidas957 at gmail dot com>
# Contributor: dakriy <aur at persignum dot com>
# shellcheck shell=bash disable=SC2034,SC2164

# Based on the classicube-git package (https://aur.archlinux.org/packages/classicube-git)

_pkgname=ClassiCube
pkgname=classicube
pkgver=1.4.0
pkgrel=1
pkgdesc="A custom Minecraft Classic compatible client written in C from scratch"
arch=('x86_64')
url="https://www.classicube.net/"
license=('BSD-3-Clause') # Main ClassiCube license
license+=('CC0-1.0') # Some function licenses (these are actually ambiguous public domain)
license+=('FTL') # Bundled FreeType license
license+=('MIT') # bundled BearSSL license
depends=('bash' 'libglvnd' 'openal' 'sdl3')
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/${_pkgname}/${_pkgname}/archive/${pkgver}.tar.gz"
        ClassiCubeLauncher)
sha256sums=('8f249f435fcce4dac083664c43077073c32c5382a485de3bcd81badf1816143f'
            'dcbfb6a3b76326eba818ff26e745d9f19951f31f1cb9eaa4b83e10d86f3b2d2e')

prepare() {
  cd "${_pkgname}-${pkgver}"

  ## TODO: Upstream most of these changes by 1.4.1

  # Don't override external/makepkg compile flags
  sed -i -e 's/CFLAGS  :=/CFLAGS ?=/' -e 's/LDFLAGS :=/LDFLAGS ?=/' misc/makefiles/linux.mk
  sed -i -e 's/CFLAGS += -pipe/#CFLAGS += -pipe/' -e 's/CFLAGS  += -g/#CFLAGS  += -g/' misc/makefiles/common_config.mk

  # Remove X11 defaults on Linux (instead using the sdl3 Make target)
  sed -i 's/-lX11 -lXi//' misc/makefiles/linux.mk
  sed -i -e '0,/DEFAULT_WIN_BACKEND CC_WIN_BACKEND_X11/{//d}' -e '0,/CC_BUILD_XINPUT2/{//d}' src/Core.h

  # Remove spammy log calls
  sed -i '/Face:/d' src/SystemFonts.c
  sed -i '/Adding/d' src/_HttpBase.h

  # Make SDL dialogs actually work
  sed -i '/SIGCHLD/d' src/Platform_Posix.c

  # Fix up the upstream desktop file
  sed -i -e 's/net.classicube.flatpak.client/ClassiCube/g' \
     -e 's/ClassiCubeLauncher/ClassiCubeLauncher %u/' misc/flatpak/net.classicube.flatpak.client.desktop
}

build() {
  make -C "${_pkgname}-${pkgver}" sdl3
}

package() {
  cd "${_pkgname}-${pkgver}"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/ClassiCube"
  install -Dm644 license.txt "${pkgdir}/usr/share/licenses/${pkgname}/license.txt"
  install -Dm644 misc/CCicon.png "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 misc/flatpak/net.classicube.flatpak.client.desktop "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # TODO: Add XDG awareness to ClassiCube by 1.4.1 (which would remove the need for the wrapper)
  install -Dm755 ../ClassiCubeLauncher "$pkgdir/usr/bin/ClassiCubeLauncher"
}
