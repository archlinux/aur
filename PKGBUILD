# Maintainer: Vincent Jousse <vincent@jousse.org> - https://vincent.jousse.org
pkgname=concentre-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Focus timer with rounds and breaks (formerly Pomodorolm)"
arch=('x86_64')
url="https://github.com/vjousse/concentre"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'gtk3' 'hicolor-icon-theme' 'glibc' 'webkit2gtk-4.1' 'libsoup' 'cairo' 'glib2' 'pango' 'gcc-libs' 'gdk-pixbuf2' 'libayatana-appindicator')
# The package still installs the `pomodorolm` binary (Tauri productName)
provides=('concentre' 'pomodorolm')
conflicts=('pomodorolm' 'pomodorolm-bin')
replaces=('pomodorolm-bin')
source=("https://github.com/vjousse/concentre/releases/download/app-v$pkgver/pomodorolm_${pkgver}_amd64.deb")
sha256sums=('e3e36459920c700663fee90d1dcb2ce135ff5615aeb5d66856c8f0e9d7c9e560')

package() {
  bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"

  # The binary is still named `pomodorolm`
  # also make it available as `concentre`
  ln -s pomodorolm "$pkgdir/usr/bin/concentre"
}
