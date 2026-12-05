# Maintainer: Antoine Aflalo <197810+Belphemur@users.noreply.github.com>
# The one Arch Linux recipe. scripts/release.mjs renders it for the release's .pkg.tar.zst and for
# the AUR (ADR 2026-12-04); never copy it. writer-bin repacks the release's .deb, so Arch never
# builds Writer a second time. The template placeholders are 0.14.0, Writer_0.14.0_amd64.deb, https://github.com/Belphemur/writer-computer/releases/download/v0.14.0/Writer_0.14.0_amd64.deb, f60f1c091bcf28a8ad9e0dfff7f9a476ca8b9219b1b082e3752b9c2e1cff1cf0.
pkgname=writer-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Fast, local-first markdown editor for writers"
arch=('x86_64')
url="https://writer.computer"
license=('GPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3')
provides=('writer')
conflicts=('writer')
options=('!strip' '!debug')
source=("Writer_0.14.0_amd64.deb::https://github.com/Belphemur/writer-computer/releases/download/v0.14.0/Writer_0.14.0_amd64.deb")
sha256sums=('f60f1c091bcf28a8ad9e0dfff7f9a476ca8b9219b1b082e3752b9c2e1cff1cf0')

package() {
  # The .deb's data.tar holds /usr/bin/writer-desktop, the desktop entry and the icons. The
  # `writer` command is the deb's post-install link (src-tauri/linux/post-install.sh), recreated
  # here so the pacman package needs no install script.
  bsdtar -xOf "$srcdir/Writer_0.14.0_amd64.deb" data.tar.* | bsdtar -xf - -C "$pkgdir"
  ln -sf writer-desktop "$pkgdir/usr/bin/writer"
}
