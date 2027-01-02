# Maintainer: Alessandro Di Ronza <ales-drnz at users dot noreply dot github dot com>
# The LICENSE beside this file (0BSD) is for the package sources alone.
# Flumael is under the PolyForm Strict License with permissions of its own, which the package installs.
pkgname=flumael-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Music player for Plex, Jellyfin, SMB and local libraries'
arch=('x86_64' 'aarch64')
url='https://github.com/ales-drnz/flumael'
license=('LicenseRef-Flumael-PolyForm-Strict')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
         'harfbuzz' 'hicolor-icon-theme' 'libatomic' 'libepoxy' 'libgcc' 'libpulse' 'libsecret'
         'libstdc++' 'libx11' 'libxi' 'pango' 'wayland')
optdepends=('org.freedesktop.secrets: keep the passwords of the servers')
provides=('flumael')
conflicts=('flumael')
# What Flumael publishes is installed unchanged.
options=('!strip' '!debug')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/ales-drnz/flumael/v$pkgver/LICENSE")
source_x86_64=("$url/releases/download/v$pkgver/Flumael-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/Flumael-$pkgver-linux-arm64.tar.gz")
sha256sums=('5444accc91f29ee1d976544a19b9502bc2142f1243205fb63566604d5a4f43e6')
sha256sums_x86_64=('34f80353cfba77397ae758563bd19ce50b6125727ba8c3e681a2e0c16158889a')
sha256sums_aarch64=('bb01bd4d1b38d2aefe1e73dba0b05ee0d9a7e775d39ba0df46a17cb3483e5c4a')

package() {
  install -d "$pkgdir/usr/lib/flumael" "$pkgdir/usr/bin"
  cp -r Flumael/{flumael,data,lib} "$pkgdir/usr/lib/flumael/"
  cp -r Flumael/share "$pkgdir/usr/"
  ln -s ../lib/flumael/flumael "$pkgdir/usr/bin/flumael"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
