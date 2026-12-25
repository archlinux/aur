# Maintainer: Tsaitang
pkgname=ishell
pkgver=4.0.56
pkgrel=1
pkgdesc='iShell Pro SSH client and remote operations desktop app'
arch=('x86_64')
url='https://www.ishell.cc/'
license=('custom')
depends=('glibc' 'libgcc' 'libstdc++' 'libayatana-appindicator' 'dbus'
         'fontconfig' 'gdk-pixbuf2' 'glib2' 'gtk3' 'pango' 'systemd-libs'
         'wayland' 'libx11' 'libxkbcommon' 'libxrandr' 'zlib')
options=('!strip')
source=("${pkgname}-${pkgver}.tar.gz::https://update.too1.net/d/ishell-pro/stable/linux-x86_64/${pkgver}/linux-x86_64-tar-gz")
sha256sums=('8fe92ea363a3382a00b14cc537c9c532bf4025bbfeed3ee3feda67eb611570c1')

package() {
  cd "$srcdir/ishell-pro"
  install -dm755 "$pkgdir/opt/ishell-pro" "$pkgdir/usr/bin"
  cp -a bin lib share "$pkgdir/opt/ishell-pro/"
  ln -s /opt/ishell-pro/bin/iShellProNative "$pkgdir/usr/bin/iShellProNative"
  ln -s /opt/ishell-pro/bin/ishellpro "$pkgdir/usr/bin/ishellpro"
  ln -s /opt/ishell-pro/bin/iShellProNative "$pkgdir/usr/bin/ishell"
  install -Dm644 share/applications/cc.ishell.pro.desktop "$pkgdir/usr/share/applications/cc.ishell.pro.desktop"
  install -Dm644 share/icons/ishell-pro.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/ishell-pro.png"
}
