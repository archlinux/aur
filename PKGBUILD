# Maintainer: Petr Hošek <petr@hosek.org>
#
# NepTune (Electron desktop app, repo justshivv/Opentune), repackaged from the
# upstream .deb. Not affiliated with upstream.

pkgname=neptune-player-bin
_name=NepTune
pkgver=1.2.0
pkgrel=1
pkgdesc="Free open-source YouTube Music player: no ads, synced lyrics, lossless add-ons (upstream Electron build)"
arch=('x86_64')
url="https://github.com/justshivv/Opentune"
license=('GPL-3.0-only')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'libgcc' 'glib2' 'glibc'
         'gtk3' 'hicolor-icon-theme' 'libcups' 'libnotify' 'libsecret' 'libx11' 'libxcb'
         'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr'
         'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'xdg-utils')
optdepends=('libappindicator-gtk3: tray icon')
provides=('neptune')
conflicts=('neptune-git')
options=('!strip' '!debug')
source=("$_name-$pkgver-linux-amd64.deb::$url/releases/download/v$pkgver/$_name-$pkgver-linux-amd64.deb")
noextract=("$_name-$pkgver-linux-amd64.deb")
sha256sums=('5d40e19a9a64c36b99c050bc1ad302d1703bc7e0d1e48b7e28d0a3d012a6fc1d')

package() {
  # The .deb is an ar archive; data.tar.* holds the payload (/opt/NepTune, /usr/share/...).
  bsdtar -xOf "$srcdir/$_name-$pkgver-linux-amd64.deb" 'data.tar.*' |
    bsdtar -xf - -C "$pkgdir" --no-same-owner

  # Command-line launcher (the .deb's postinst does this via update-alternatives).
  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/$_name/neptune "$pkgdir/usr/bin/neptune"

  # Debian-only extras that Arch has no use for.
  rm -rf "$pkgdir/usr/share/doc"

  # Bundled Electron/Chromium licenses.
  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /opt/$_name/LICENSE.electron.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  ln -s /opt/$_name/LICENSES.chromium.html "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
