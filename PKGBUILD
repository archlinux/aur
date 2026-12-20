# Maintainer: KADHIRAVANEG <kadhiravanegk@gmail.com>
pkgname=cachysaver
pkgver=0.12.11
pkgrel=4
pkgdesc='Omarchy-inspired terminal screensaver for CachyOS and niri'
url='https://github.com/KADHIRAVANEG/cachysaver'
arch=('any')
license=('MIT' 'BSD-3-Clause')
depends=('bash' 'coreutils' 'python>=3.11' 'util-linux' 'figlet' 'python-terminaltexteffects>=0.15.0')
optdepends=('swayidle: idle launch and resume' 'niri: Wayland compositor integration' 'jq: output placement on niri' 'kitty: terminal emulator' 'foot: terminal emulator' 'alacritty: terminal emulator' 'swaylock: optional lock after exit')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'cachysaver-setup'
        'setup-command.patch')
sha256sums=('2dd3f0a1ddf4dfa625f95a1daa5e3b1d018b9403856d0da7646f0d0bc32d21cb'
            '4f8d7bd95460b23e388b11e9b58b4bc14a32add85c59d5b6651101a144ca394e'
            '10899f79cd7afe640f80deba2230b6e702e6776e107af453d9b8906f91ea7f0a')

prepare() {
  local root="$srcdir/$pkgname-$pkgver"
  patch -d "$root" -Np1 -i "$srcdir/setup-command.patch"
  # Delta's upstream header supplies attribution without redistribution terms.
  # The AUR variant uses the Standard font supplied by its figlet dependency.
  sed -i 's/"logo_font": "delta"/"logo_font": "standard"/' "$root/bin/cachysaver-config"
  sed -i 's/^logo_font = "delta".*/logo_font = "standard"/' "$root/cachysaver.toml.example"
  figlet -f standard -w 200 CACHYOS > "$root/branding/screensaver.txt"
  figlet -f standard -w 200 CACHYSAVER > "$root/branding/installer-logo.txt"
}

package() {
  local root="$srcdir/$pkgname-$pkgver"
  install -Dm755 "$srcdir/cachysaver-setup" "$pkgdir/usr/lib/cachysaver/setup"
  install -Dm644 "$root/man/cachysaver.1" "$pkgdir/usr/share/man/man1/cachysaver.1"
  for name in cachysaver cachysaver-update cachysaver-banner cachysaver-brand cachysaver-config cachysaver-motion cachysaver-effects cachysaver-halo cachysaver-tide cachysaver-noctalia cachysaver-pick-terminal cachysaver-render; do
    install -Dm755 "$root/bin/$name" "$pkgdir/usr/bin/$name"
  done
  install -Dm644 "$root/branding/screensaver.txt" "$pkgdir/usr/share/cachysaver/branding/screensaver.txt"
  install -Dm644 "$root/branding/installer-logo.txt" "$pkgdir/usr/share/cachysaver/branding/installer-logo.txt"
  install -Dm644 "$root/assets/car-sprite.txt" "$pkgdir/usr/share/cachysaver/assets/car-sprite.txt"
  install -Dm644 "$root/noctalia/plugin.toml" "$pkgdir/usr/share/cachysaver/noctalia/plugin.toml"
  install -Dm644 "$root/noctalia/widget.luau" "$pkgdir/usr/share/cachysaver/noctalia/widget.luau"
  install -Dm644 "$root/cachysaver.toml.example" "$pkgdir/usr/share/cachysaver/cachysaver.toml.example"
  install -Dm644 "$root/config/swayidle.conf.example" "$pkgdir/usr/share/cachysaver/swayidle.conf.example"
  install -Dm644 "$root/config/niri-window-rule.kdl.example" "$pkgdir/usr/share/cachysaver/niri-window-rule.kdl.example"
  install -Dm644 "$root/noctalia/translations/en.json" "$pkgdir/usr/share/cachysaver/noctalia/translations/en.json"
  install -Dm644 "$root/README.md" "$pkgdir/usr/share/doc/cachysaver/README.md"
  install -Dm644 /usr/share/licenses/figlet/LICENSE "$pkgdir/usr/share/licenses/cachysaver/FIGlet-LICENSE"
  install -Dm644 "$root/LICENSE" "$pkgdir/usr/share/licenses/cachysaver/LICENSE"
}
