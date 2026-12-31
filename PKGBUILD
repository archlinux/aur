# Maintainer: Jameel Sawafta <97611802+JameelSawafta@users.noreply.github.com>
#
# Lamhix from the archive of a release, for Arch and what is built on it. It is written at
# https://github.com/lamhix/lamhix, where tools/release sets the version and the sum.
pkgname=lamhix-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Keyboard launcher: apps, files, windows, clipboard history, snippets, sums and extensions in one box"
arch=(x86_64)
url="https://lamhix.com"
license=(GPL-3.0-or-later)
depends=(fontconfig glibc hicolor-icon-theme libgcc libglvnd libxcb libxkbcommon libxkbcommon-x11 vulkan-driver vulkan-icd-loader wayland)
optdepends=(
  "xdotool: paste into other apps and expand snippets on X11"
  "wl-clipboard: copy on Wayland, and take the selected text"
  "xclip: take the selected text on X11"
  "tesseract: copy text from the screen"
  "tesseract-data-eng: English text from the screen"
  "grim: text from the screen on sway and Hyprland"
  "slurp: text from the screen on sway and Hyprland"
)
provides=(lamhix)
conflicts=(lamhix)
# It is stripped already, and the licenses belong to exactly this program.
options=(!strip !debug)
install=lamhix.install
_name="lamhix-$pkgver-linux-x86_64"
source=("https://github.com/lamhix/lamhix/releases/download/v$pkgver/$_name.tar.gz")
sha256sums=("a33a1dbfa8bb28a6484b2bea6f0e3dde50efb07eb29585b683679dba01141a8b")

package() {
  cd "$_name"
  install -Dm755 lamhix "$pkgdir/usr/bin/lamhix"
  install -Dm644 lamhix.desktop "$pkgdir/usr/share/applications/lamhix.desktop"
  install -Dm644 lamhix.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/lamhix.png"
  install -Dm644 LICENSE THIRD-PARTY-LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
