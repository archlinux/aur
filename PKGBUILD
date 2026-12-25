# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
# Updated per release with tools/aur/update-pkgbuild.sh (see docs/release.md).

pkgname=dispofold-bin
pkgver=0.63.0
pkgrel=1
pkgdesc='Dienstplanung für Leitstellen: Dienstplan, Wünsche, Abwesenheiten und automatische Planung (Desktop-Programm)'
arch=('x86_64' 'aarch64')
url='https://github.com/mschabhuettl/dispofold'
license=('AGPL-3.0-only')
# Linked by the program window (gtk3, webkit2gtk-4.1, ...) and the bundled Java runtime (libx*, for the dialogs of
# dispofold --change-password); the deb's Java runtime is bundled, so no java-runtime.
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'libx11'
         'libxext' 'libxi' 'libxrender' 'libxtst' 'webkit2gtk-4.1')
provides=('dispofold')
conflicts=('dispofold')
# The bundled Java runtime and the app come as built by the release; nothing to strip or to split off.
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/Dispofold-$pkgver-linux-amd64.deb")
source_aarch64=("$url/releases/download/v$pkgver/Dispofold-$pkgver-linux-arm64.deb")
sha256sums_x86_64=('329dbd45f19149db9dc5dd90c595331d27a7e41f184228cb1c74d220187a1ab8')
sha256sums_aarch64=('084d80fe188bd0234c67ecb2631501d694ebe0f2cf24e936c268d808bbf1e73e')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # Updates come from the package manager: the program then never checks, downloads or installs one itself.
  echo 'yay -Syu dispofold-bin' > "$pkgdir/usr/lib/Dispofold/PACKAGE_MANAGER"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
