# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
# Updated per release with tools/aur/update-pkgbuild.sh (see docs/release.md).

pkgname=dispofold-bin
pkgver=0.55.0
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
sha256sums_x86_64=('8a246e584ded0d9637524ecf518c872eecdb2867474f11d0dc188ff7a008f7cb')
sha256sums_aarch64=('2718a134202b1c1c1a2e0dca5b65791c4ad5d38fc89cef80f38815aeb0ffadb2')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # Updates come from the package manager: the program then never checks, downloads or installs one itself.
  echo 'yay -Syu dispofold-bin' > "$pkgdir/usr/lib/Dispofold/PACKAGE_MANAGER"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
