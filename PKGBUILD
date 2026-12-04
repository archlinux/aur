pkgname=ibus-areca-bin
_pkgname=ibus-areca
pkgver=0.1.25
pkgrel=1
pkgdesc='Areca Vietnamese input method for IBus using the Bamboo engine'
arch=('x86_64')
url='https://github.com/xhkzeroone/ibus-areca'
license=('MIT')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-git")
depends=(
  'ibus'
  'glib2'
  'libxkbcommon'
  'gtk4'
  'python'
  'python-gobject'
  'gdk-pixbuf2'
  'libinput'
  'libei'
  'libportal'
  'systemd-libs'
  'dbus'
)
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
noextract=("$_pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
sha256sums=('57cae65ce891d4a40bf83502bd77f22184e5d884f7c854c86acd2c08929ea941')
options=(!debug !strip)

package() {
  bsdtar -xf "$srcdir/$_pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst" \
    -C "$pkgdir" --exclude='.PKGINFO' --exclude='.BUILDINFO' \
    --exclude='.MTREE' --exclude='.INSTALL'
}
