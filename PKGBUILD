pkgname=rdesk-util-bin
pkgver=1.2.2
pkgrel=2
pkgdesc="GUI and CLI for remote desktop administration over the LAN."
arch=('x86_64')
url="https://github.com/mijocecr/rdesk-util"
license=('MIT')
provides=('rdesk-util')
conflicts=('rdesk-util')

depends=(
  'glibc'
  'gcc-libs'
  'wayland'
  'xdg-desktop-portal' # captura de pantalla y control de escritorio
  'pipewire'           # transporte de frames
  'libei'              # inyeccion de raton/teclado en el host
)

optdepends=(
  'xdg-desktop-portal-kde: portal de escritorio en KDE'
  'xdg-desktop-portal-gtk: portal de escritorio en GTK'
)

options=('!debug' '!strip')

source=("https://github.com/mijocecr/rdesk-util/releases/download/rdesk-util_v1.2.2/RDESK-Util.tar.gz")
sha256sums=('7cfab5be589c22ddb638887351daba268dc415098fa43679c12594353458148d')

package() {
  install -d "$pkgdir/usr/lib/rdesk-util"

  # Copiar el contenido del tarball excluyendo el propio archivo fuente.
  find "$srcdir" -maxdepth 1 ! -name '.' ! -name '..' ! -name 'RDESK-Util.tar.gz' \
    -exec cp -r {} "$pkgdir/usr/lib/rdesk-util/" \;

  chmod +x "$pkgdir/usr/lib/rdesk-util/RDESK-Util"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/rdesk-util/RDESK-Util "$pkgdir/usr/bin/rdesk-util"

  install -Dm644 "$srcdir/rdesk-util.desktop" "$pkgdir/usr/share/applications/rdesk-util.desktop"
  install -Dm644 "$srcdir/rdesk-util.png" "$pkgdir/usr/share/pixmaps/rdesk-util.png"
}
