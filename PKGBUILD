# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
# Updated per release with tools/aur/update-pkgbuild.sh (see docs/release.md).

pkgname=dispofold-bin
pkgver=0.77.0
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
sha256sums_x86_64=('22745e4aa7121d645017f330b218a2bb2b8102102e9ee369e5046d38fa2adf43')
sha256sums_aarch64=('cf13153cdbf99aed6474b0223742899aead3f73870de07e8efa1429213c99348')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # Updates come from the package manager: the program then never checks, downloads or installs one itself.
  echo 'yay -Syu dispofold-bin' > "$pkgdir/usr/lib/Dispofold/PACKAGE_MANAGER"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgdir/usr/lib/Dispofold/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
