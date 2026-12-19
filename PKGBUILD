# Maintainer: xtermium <support@xtermium.com>
# Repackages the nightly build's .deb: main as it stands, built every night it changed. It
# replaces the release (same app, same data in ~/.xtermium). pkgver is the build time, from the
# `nightly` release's name; the file's URL never changes, so a new build fails the checksum until
# the bump (aur.yml) has run.
pkgname=xtermium-nightly-bin
_pkgname=xtermium
pkgver=20261219.020042
pkgrel=1
pkgdesc='Terminal and session manager for humans and agents (nightly build)'
arch=('x86_64')
url='https://xtermium.com'
license=('Apache-2.0')
# libayatana-appindicator is loaded at run time for the tray icon (Settings > Keep running).
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libgcc' 'hicolor-icon-theme'
         'libayatana-appindicator' 'libsoup3' 'systemd-libs' 'webkit2gtk-4.1')
optdepends=('openh264: H.264 video in remote desktops')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver.deb::https://github.com/xtermium/xtermium/releases/download/nightly/${_pkgname}_nightly_amd64.deb")
sha256sums=('a9581b2e78f01b279f945bdb1ca59e3a8be37a0fb8f9ad7cc49aa6f0ee1677ac')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  cd "$pkgdir/usr/share"
  # The .deb puts the 256 px icon in hicolor/256x256@2, which no icon theme reads.
  mv icons/hicolor/256x256@2 icons/hicolor/256x256
  # The .deb's desktop file has an empty Categories=.
  sed -i 's/^Categories=$/Categories=System;TerminalEmulator;/' applications/$_pkgname.desktop
  install -d licenses/$pkgname
  ln -s /usr/lib/$_pkgname/LICENSE /usr/lib/$_pkgname/NOTICE licenses/$pkgname/
}
