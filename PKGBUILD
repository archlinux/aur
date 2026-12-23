# Maintainer: Bingusfan360 <bingusfan360@proton.me>

pkgname=moth-terminal
pkgver=0.5.0
pkgrel=1
pkgdesc="MothTerm: pure-MOSS Kitty/Konsole-class TrueColor SDL2 graphical terminal emulator"
arch=('x86_64')
url="https://gitlab.com/Bingusfan360/moth-terminal"
license=('AGPL-3.0-or-later')
depends=('glibc' 'bash' 'sdl2')
optdepends=(
  'ttf-jetbrains-mono-nerd: crisp Nerd Font rendering'
  'ttf-dejavu: monospace fallback font'
  'ttf-liberation: monospace fallback font'
)
makedepends=('moss-language>=0.5.0' 'gcc')
options=('!debug')
source=("$url/-/archive/v${pkgver}/moth-terminal-v${pkgver}.tar.gz")
sha256sums=('d5a3c4a7d5e3d1191c332de14c979f984ffcc7589c2e1a8018b9b0e0ce2f7e58')

build() {
  cd "moth-terminal-v${pkgver}"
  mkdir -p build
  MOSS_ALLOW_FS=1 moss-lang build --target c --release src/main.moss -o build/moth-terminal.elf
}

package() {
  cd "moth-terminal-v${pkgver}"
  install -Dm755 build/moth-terminal.elf "$pkgdir/usr/lib/moth-terminal/moth-terminal.elf"

  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/moth-terminal" <<'WRAP'
#!/usr/bin/env bash
export MOSS_ALLOW_FS=1
exec /usr/lib/moth-terminal/moth-terminal.elf "$@"
WRAP
  chmod 755 "$pkgdir/usr/bin/moth-terminal"
  ln -s moth-terminal "$pkgdir/usr/bin/mothterm"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/moth-terminal.desktop" <<'DESK'
[Desktop Entry]
Type=Application
Name=MothTerm
GenericName=Terminal Emulator
Comment=Pure-MOSS TrueColor graphical terminal emulator (Linux & MOTH OS VT core)
Exec=/usr/bin/moth-terminal
Icon=utilities-terminal
Terminal=false
Categories=System;TerminalEmulator;
StartupWMClass=MothTerm
DESK

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
