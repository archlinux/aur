# Maintainer: Nils Pukropp <contact@narl.io>
pkgname=axion-stream-bin
pkgver=2.8.0
pkgrel=1
pkgdesc="Axion Stream, the Proton Stream build that also signs in to self-hosted Axion servers; not affiliated with Proton AG (binaries)"
arch=('x86_64')
url="https://github.com/narrrl/proton-stream"
_repo="https://github.com/narrrl/proton-stream"
license=('MIT')
depends=('mpv' 'libsecret' 'webkit2gtk-4.1' 'gtk3' 'libsoup3' 'cairo' 'gdk-pixbuf2'
         'glib2' 'dbus' 'libglvnd' 'libxkbcommon' 'libx11' 'wayland'
         'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=('gnome-keyring: credential storage over the Secret Service API'
            'kwallet: credential storage over the Secret Service API')
provides=("${pkgname%-bin}=$pkgver" 'pstr')
# The Axion build's command-line tool is also called pstr.
conflicts=("${pkgname%-bin}" 'proton-stream' 'proton-stream-git' 'proton-stream-bin')
# Upstream ships binaries already built on Ubuntu 24.04; do not rewrite them.
options=('!strip' '!debug')
_archive="axion-stream-$pkgver-x86_64-unknown-linux-gnu"
# The release tarball holds the binaries, the Axion icon and the license. It
# has no desktop entry, so package() writes one.
source=("$_archive.tar.gz::$_repo/releases/download/v$pkgver/$_archive.tar.gz")
sha256sums=('4524d269c005d2d466f2f2350800f4e6092585550b41a20d9f2b5dcff8556127')

package() {
  cd "$srcdir/$_archive"
  install -Dm755 axion-stream "$pkgdir/usr/bin/axion-stream"
  install -Dm755 pstr "$pkgdir/usr/bin/pstr"
  install -Dm644 io.narl.axion-stream.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.narl.axion-stream.svg"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/io.narl.axion-stream.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Axion Stream
GenericName=Media Library
Comment=Browse and stream Proton Drive and self-hosted Axion folders
Exec=axion-stream
Icon=io.narl.axion-stream
Terminal=false
Categories=AudioVideo;Video;Player;
Keywords=axion;proton;drive;stream;video;media;library;
StartupNotify=true
SingleMainWindow=true
DESKTOP
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
