# Maintainer: Parham Alvani <parham.alvani@gmail.com>

pkgname=daftar-bin
pkgver=0.42.0
pkgrel=1
pkgdesc="A native GTK app and a command line for an Obsidian vault in a Git repository"
arch=(x86_64)
url="https://elcuaderno.github.io/"
license=('GPL-3.0-only' 'OFL-1.1')
depends=(gtk4 'libadwaita>=1.7' webkitgtk-6.0 gtksourceview5 vte4 pango cairo glib2 graphene libsoup3 gcc-libs glibc)
optdepends=('git: syncing the vault'
            'neovim: the Neovim editing mode'
            'librsvg: SVG pictures in the editor'
            'webp-pixbuf-loader: WebP pictures in the editor'
            'libavif: AVIF pictures in the editor')
provides=('daftar' 'daftar-cli')
conflicts=('daftar' 'daftar-cli' 'daftar-cli-bin')
source=("https://github.com/elcuaderno/daftar-linux/releases/download/v${pkgver}/daftar-${pkgver}-x86_64.tar.gz"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/elcuaderno/daftar-linux/v${pkgver}/LICENSE")
sha256sums=('1d0da57f547ef81fb5cb2b231e5f0fd8e5b6fdfd7a5771cbd0711f3a224b952b'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
  install -Dm755 daftar "$pkgdir/usr/bin/daftar"
  install -Dm755 daftar-cli "$pkgdir/usr/bin/daftar-cli"
  install -Dm644 me.parham1995.notes.desktop "$pkgdir/usr/share/applications/me.parham1995.notes.desktop"
  install -Dm644 me.parham1995.notes.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/me.parham1995.notes.png"
  # Releases up to 0.40.1 have no metainfo in their archive.
  if [[ -f me.parham1995.notes.metainfo.xml ]]; then
    install -Dm644 me.parham1995.notes.metainfo.xml "$pkgdir/usr/share/metainfo/me.parham1995.notes.metainfo.xml"
  fi
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # The licences of the fonts in the binary. Releases up to 0.41.0 have no such fonts.
  local font
  for font in literata vazirmatn; do
    if [[ -f fonts/$font/OFL.txt ]]; then
      install -Dm644 "fonts/$font/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/$font-OFL.txt"
    fi
  done
  # The completions call daftar-cli back, so they follow its commands and the vault's notes.
  local cli="$pkgdir/usr/bin/daftar-cli"
  install -d "$pkgdir/usr/share/bash-completion/completions" "$pkgdir/usr/share/zsh/site-functions" "$pkgdir/usr/share/fish/vendor_completions.d"
  "$cli" completions bash > "$pkgdir/usr/share/bash-completion/completions/daftar-cli"
  "$cli" completions zsh > "$pkgdir/usr/share/zsh/site-functions/_daftar-cli"
  "$cli" completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/daftar-cli.fish"
  "$cli" man --dir "$pkgdir/usr/share/man/man1"
}
