# Maintainer: erenkaplan <erenkaplansec@gmail.com>
pkgname=redtty-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Browse and watch YouTube from the terminal'
arch=('x86_64' 'aarch64')
url='https://github.com/nulldistrict/redtty'
license=('GPL-3.0-or-later' 'MIT')
depends=('curl' 'yt-dlp')
optdepends=('mpv: play videos (default player)'
            'vlc: play videos'
            'fzf: fzf interface'
            'rofi: rofi interface'
            'gum: gum interface'
            'wl-clipboard: copy addresses on Wayland'
            'xclip: copy addresses on X11'
            'ffmpeg: convert downloads to audio')
provides=('redtty')
conflicts=('redtty')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/redtty-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/redtty-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('e8d3559ae8d256e6960aced5ff83347878e3da82fb11839cea2063ff787d90f6')
sha256sums_aarch64=('cbb1e00ca4615af8a63f5be02f64b5a568aeb4b5b5fce7a04427cc3773f4905c')

package() {
  cd "redtty-$pkgver-linux-$CARCH"
  install -Dm755 redtty "$pkgdir/usr/bin/redtty"
  install -Dm644 redtty.desktop "$pkgdir/usr/share/applications/redtty.desktop"
  install -Dm644 completions/redtty.bash "$pkgdir/usr/share/bash-completion/completions/redtty"
  install -Dm644 completions/_redtty "$pkgdir/usr/share/zsh/site-functions/_redtty"
  install -Dm644 completions/redtty.fish "$pkgdir/usr/share/fish/vendor_completions.d/redtty.fish"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" licenses/*.txt
}
