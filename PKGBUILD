# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlnc-bin
_pkgname=owlnc
pkgver=0.1.1
pkgrel=1
pkgdesc='Wayland notification daemon: toasts, searchable history, a notification window, rules, chimes and an MCP server (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlnc'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon sqlite)
optdepends=('pipewire: chimes (pw-play)'
            'otf-geist-mono-nerd: the font the design is drawn in'
            'chezmoi: let the window save settings into a chezmoi source')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Built and tested in a clean Arch container by owlnc's release workflow
# (.gitea/workflows/release.yml), which also bumps this file on each tag.
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('1450cb2d435b52d7835519c447c876d6812048f64206074d6250072d5f60b7d6f408d6eeb6bbf7a4e1a8a4fb3d9d9a1f482d52be42ada2e83aa33375b450e80d')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlnc "$pkgdir/usr/bin/owlnc"
  # A user unit: `systemctl --user enable --now owlnc` after stopping the
  # notification server you had.
  install -Dm644 owlnc.service "$pkgdir/usr/lib/systemd/user/owlnc.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 DESIGN.md "$pkgdir/usr/share/doc/$_pkgname/DESIGN.md"
}
