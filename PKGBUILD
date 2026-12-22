# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
# Updated per release with tools/aur/update-pkgbuild.sh (see docs/release.md).

pkgname=dispofold-bin
pkgver=0.59.0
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
sha256sums_x86_64=('d8a1403806665a373ae5cedfc3a20067b9eef7611b6bc34ef063941519216070')
sha256sums_aarch64=('c74a14034471f7f894091a83ef4f22680b2a8108485e421012a50131335290ff')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # Updates come from the package manager: the program then never checks, downloads or installs one itself.
  echo 'yay -Syu dispofold-bin' > "$pkgdir/usr/lib/Dispofold/PACKAGE_MANAGER"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
