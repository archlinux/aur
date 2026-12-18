# Maintainer: Rodrigo <rbgameslinux@users.noreply.github.com>

pkgname=distrotune
pkgver=2.1.3
pkgrel=1
pkgdesc='Interface gráfica GTK4/Libadwaita para pós-instalação e ajustes no Arch Linux e derivados'
arch=('any')
url='https://github.com/rbgameslinux/distrotune'
license=('GPL-3.0-or-later')
conflicts=('arch-setup')
replaces=('arch-setup')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita' 'polkit')
optdepends=(
  'cachyos-settings: scripts eac-setup/eac-status da página EAC-V2 CachyOS'
  'appstream: catálogo de aplicativos na página Adicionar/Remover'
  'archlinux-appstream-data: metadados do catálogo AppStream'
  'librsvg: renderização de ícones SVG na loja'
  'paru: instalação de pacotes AUR (alternativa: yay)'
  'yay: instalação de pacotes AUR (alternativa: paru)'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/rbgameslinux/distrotune/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4c14c1b242d2720f557e7808865330a12fd7e3d50d4705959601d99ce38b7847')

check() {
  cd "$pkgname-$pkgver"
  python3 -m unittest discover -s tests -q
}

package() {
  cd "$pkgname-$pkgver"

  local libdir="$pkgdir/usr/lib/$pkgname"

  install -d "$libdir" \
    "$pkgdir/usr/bin" \
    "$pkgdir/usr/share/applications" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps" \
    "$pkgdir/usr/share/licenses/$pkgname"

  cp -a distrotune "$libdir/"
  find "$libdir" -type d -name '__pycache__' -prune -exec rm -rf {} +
  find "$libdir" -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete

  install -Dm755 packaging/distrotune-launcher "$pkgdir/usr/bin/distrotune"
  # Compatibilidade temporária: o comando antigo continua funcionando por
  # uma versão. Remover na próxima release.
  ln -s distrotune "$pkgdir/usr/bin/arch-setup"
  install -Dm644 packaging/io.github.rbgameslinux.DistroTune.desktop \
    "$pkgdir/usr/share/applications/io.github.rbgameslinux.DistroTune.desktop"
  install -Dm644 packaging/io.github.rbgameslinux.DistroTune.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.rbgameslinux.DistroTune.svg"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
