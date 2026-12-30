# Maintainer: CoderDayton <coderdayton14@gmail.com>

pkgname=nightcap-mac-bin
pkgver=0.3.3
pkgrel=1
pkgdesc="Runs Roblox's macOS client on Linux (release package)"
arch=('x86_64')
url='https://github.com/CoderDayton/nightcap-mac'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'curl'
  'ffmpeg'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'harfbuzz'
  'hicolor-icon-theme'
  'kirigami'
  'kwindowsystem'
  'libelf'
  'libgcc'
  'libpng'
  'libsecret'
  'libsoup3'
  'libstdc++'
  'libyaml'
  'llvm-libs>=22'
  'minizip'
  'openssl'
  'pango'
  'qt6-declarative'
  'qt6-svg'
  'sdl3>=3.4'
  'sdl3_ttf'
  'vulkan-icd-loader'
  'webkitgtk-6.0'
  'zlib'
)
optdepends=('gamemode: Feral GameMode integration'
            'openxr: VR in OpenXR headsets')
provides=('nightcap-mac')
conflicts=('nightcap-mac' 'nightcap-mac-git')
options=('!debug' '!strip')
source=("https://github.com/CoderDayton/nightcap-mac/releases/download/v${pkgver}/nightcap-mac-${pkgver}-1-x86_64.pkg.tar.zst")
noextract=("nightcap-mac-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=('21b328f88fa1845e27149faf4aecca8c31a65bdbe7615ba85dca7556f8f13e12')

package() {
  bsdtar -xf "${srcdir}/nightcap-mac-${pkgver}-1-x86_64.pkg.tar.zst" \
    -C "${pkgdir}" --exclude='.PKGINFO' --exclude='.BUILDINFO' --exclude='.MTREE'
}
