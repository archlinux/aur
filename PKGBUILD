# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlnc-bin
_pkgname=owlnc
pkgver=0.1.2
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
b2sums=('0cb91b96fa72dc5a7ec54e9ee4621e58b4d384f5872bc80ef1cc8799975735a70abe822a721747b3cddca7fc7bffbefe3c02d48e09863c1126047bea9bdc4930')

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
