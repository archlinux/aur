# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: 0BSD

pkgname=zsh-flight-deck
pkgver=1.0.2
pkgrel=1
pkgdesc='Modular Zsh prompt, interactive utilities and Linux system summary'
arch=('any')
url='https://github.com/obriante/zsh-flight-deck'
license=('GPL-3.0-or-later')
depends=('zsh' 'coreutils')
checkdepends=('diffutils' 'grep')
optdepends=('git: show branch and working tree state'
            'ttf-nerd-fonts-symbols: render prompt symbols'
            'fzf: enable fuzzy selection'
            'zoxide: track directory history'
            'eza: provide the lt and lx aliases'
            'bat: provide the viewcode alias'
            'lazygit: open the Git interface'
            'yazi: open the terminal file manager'
            'zsh-autosuggestions: enable inline suggestions'
            'zsh-syntax-highlighting: highlight commands'
            'terminator: enable the optional F5 binding in Terminator')
source=("$url/releases/download/v$pkgver/zsh-flight-deck-$pkgver.tar.gz")
sha256sums=('7d408727cc163c454c9cd92135ea870d482ee20e70d42025e1a01da6816984ac')

check() {
  cd "zsh-flight-deck-$pkgver"
  bash tests/test_zsh_flight_deck.sh
  local module
  for module in src/*.zsh; do zsh -fn "$module"; done
}

package() {
  cd "zsh-flight-deck-$pkgver"
  install -Dm644 src/*.zsh -t "$pkgdir/usr/share/zsh/plugins/$pkgname"
  install -Dm644 README.md AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
