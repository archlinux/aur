# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlnc-bin
_pkgname=owlnc
pkgver=0.1.9
pkgrel=1
pkgdesc='Wayland notification daemon: toasts, searchable history, a notification window, rules, chimes and an MCP server (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlnc'
license=(GPL-3.0-or-later MIT Apache-2.0 LGPL-2.1-or-later)
depends=(gcc-libs glibc libxkbcommon sqlite)
optdepends=('pipewire: chimes (pw-play)'
            'otf-geist-mono-nerd: the font the design is drawn in'
            'chezmoi: let the window save settings into a chezmoi source')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The release binary carries no debug info, so a -debug package would be empty.
options=(!debug)
# The source of truth for owlnc-bin on the AUR: owlnc's release workflow
# (.gitea/workflows/release.yml) copies this file into the AUR clone on each
# tag, then sets pkgver, pkgrel and b2sums. Edit it here, never on the AUR.
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('48760dd9af49a257b870592d1e2708c1d6e979bb7a24ed6add3e026a182c978f4f541d200fc186b3208ca5bb84ed3fb247196eaea8c1458c13efa020f32b2835')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlnc "$pkgdir/usr/bin/owlnc"
  # A user unit: `systemctl --user enable --now owlnc` after stopping the
  # notification server you had.
  install -Dm644 owlnc.service "$pkgdir/usr/lib/systemd/user/owlnc.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  # owlkit's built-in themes, compiled in (THEMES.md says which is which).
  for f in Apache-2.0-TokyoNight.txt LGPL-2.1-or-later-Adwaita.txt THEMES.md; do
    install -Dm644 "$f" "$pkgdir/usr/share/licenses/$pkgname/$f"
  done
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 DESIGN.md "$pkgdir/usr/share/doc/$_pkgname/DESIGN.md"
}
