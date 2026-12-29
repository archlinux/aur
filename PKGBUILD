# Maintainer: studentofknowledge1 <iresearch at tutanota dot com>
# The Arch package: the release's .deb repacked, so it carries the same files (the app, its packed data, the menu entry and the
# icons) on the system's WebKitGTK. scripts/build.sh and the release workflow make it from the .deb they have just built, put
# beside it (makepkg then downloads nothing). scripts/aur.sh copies it to the AUR with the release's sha256 in place of SKIP.
# The first start prepares the data in ~/.local/share/org.talib.hadith (about 1.5 GB), which the package's removal leaves.
pkgname=talib-hadith-bin
_ver=1.0.2 # the app's version (Cargo.toml); scripts/build-all.sh checks they agree
pkgver=${_ver//-/}
pkgrel=1
pkgdesc='Talib al-Hadith (موسوعة طالب الحديث): the books of hadith, their chains, narrators and services, offline'
arch=('x86_64')
url='https://github.com/studentofknowledge1/hadeth-encyclopedia'
license=('GPL-3.0-only')
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'gdk-pixbuf2' 'dbus' 'xdg-utils' 'gcc-libs' 'glibc')
provides=('talib-hadith')
conflicts=('talib-hadith')
options=('!strip' '!debug')
source=("talib_${_ver}_amd64.deb::$url/releases/download/v${_ver}/talib_${_ver}_amd64.deb")
sha256sums=('bec7a1c25b304505dd25ecf244a8ebe38bc6301ff3e3f1ceb4bb7ab47e1e7184')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # the licences of the program, its fonts and its icons, where Arch keeps them
  install -d "$pkgdir/usr/share/licenses"
  mv "$pkgdir/usr/lib/talib/licenses" "$pkgdir/usr/share/licenses/$pkgname"
}
