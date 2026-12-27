# Maintainer: Vincent Jousse <vincent@jousse.org> - https://vincent.jousse.org
pkgname=concentre-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="Pomodoro style focus timer (formerly Pomodorolm)"
arch=('x86_64')
url="https://github.com/vjousse/concentre"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'gtk3' 'hicolor-icon-theme' 'glibc' 'webkit2gtk-4.1' 'libsoup' 'cairo' 'glib2' 'pango' 'gcc-libs' 'gdk-pixbuf2' 'libayatana-appindicator')
# The package still installs the `pomodorolm` binary (Tauri productName)
provides=('concentre' 'pomodorolm')
conflicts=('pomodorolm' 'pomodorolm-bin')
replaces=('pomodorolm-bin')
source=("https://github.com/vjousse/concentre/releases/download/app-v$pkgver/pomodorolm_${pkgver}_amd64.deb")
sha256sums=('5335396966758dfc1961e845d76871f368d65295b001c1dcd5c4f354a7c45c93')

package() {
  bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"

  # The binary is still named `pomodorolm`
  # also make it available as `concentre`
  ln -s pomodorolm "$pkgdir/usr/bin/concentre"
}
