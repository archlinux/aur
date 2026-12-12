# Maintainer: studentofknowledge1 <iresearch at tutanota dot com>
# The Arch package: the release's .deb repacked, so it carries the same files (the app, the packed dbs, the .desktop
# file and the icons) on the system's WebKitGTK. tools/package.sh and the packages workflow build it from the .deb
# they have just built, put beside it (makepkg then downloads nothing). tools/aur.sh copies it to the AUR with the
# release's sha256 in place of SKIP.
pkgname=sibawayh-bin
_ver=1.0.4 # the app's version (src-tauri/tauri.conf.json); tools/package.sh checks they agree
pkgver=${_ver//-/}
pkgrel=1
pkgdesc='The classical Arabic lexicon, with its books (offline)'
arch=('x86_64')
url='https://github.com/studentofknowledge1/sibawayh-app'
license=('GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3')
provides=('sibawayh')
conflicts=('sibawayh')
options=('!strip' '!debug')
source=("Sibawayh_${_ver}_amd64.deb::$url/releases/download/v${_ver}/Sibawayh_${_ver}_amd64.deb")
sha256sums=('6006c73dcec2ccb3e5d1baae2d08a022bff28da9bf0758fcf69a66cf366c997d')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
}
