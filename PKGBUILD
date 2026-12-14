# Maintainer: Milen Stefanov <4518429+m1llen1um@users.noreply.github.com>
pkgname=poorigator-bin
_pkgname=poorigator
pkgver=0.2.1
pkgrel=1
pkgdesc="A poor man's Navigator for the ZSA Voyager, powered by a Logitech M575"
arch=('x86_64')
url="https://github.com/m1llen1um/poorigator-app"
license=('MIT')
# What the binary links (readelf -d); WebKitGTK and GTK are the window's.
depends=('cairo' 'dbus' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libsoup3' 'systemd-libs'
         'webkit2gtk-4.1')
optdepends=('hyprland: turn the M575 (rotation profiles)'
            'zsa-udev: lets your user talk to the Voyager')
provides=("$_pkgname")
conflicts=("$_pkgname")
install=$_pkgname.install
options=('!debug')
_dir=$_pkgname-v$pkgver-x86_64-unknown-linux-gnu
source=("$_dir.tar.gz::$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('4a78226e0b3ca6f54f5885bccb17786fbecf33d21d38c30ee86cfd2ff271fe63')

package() {
  cd "$_dir"
  install -Dm755 $_pkgname -t "$pkgdir/usr/bin/"
  # The release's unit starts /usr/local/bin/poorigator; the package's binary is in /usr/bin.
  sed 's|^ExecStart=.*|ExecStart=/usr/bin/poorigator daemon|' packaging/$_pkgname.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/$_pkgname.service"
  install -Dm644 packaging/70-poorigator.rules -t "$pkgdir/usr/lib/udev/rules.d/"
  install -Dm644 packaging/$_pkgname.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 packaging/$_pkgname.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE THIRD-PARTY-NOTICES.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
