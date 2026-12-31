# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=blud-bin
pkgver=0.52.0
pkgrel=1
pkgdesc='Unofficial native app for T3 Code: see which coding agent needs you, and read, answer and steer them all'
arch=('x86_64')
url='https://github.com/OneNoted/blud'
license=('MIT' 'OFL-1.1')
depends=(
  'curl'
  'fontconfig'
  'freetype2'
  'glibc'
  'harfbuzz'
  'hicolor-icon-theme'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'openssl'
  'ttf-font'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  't3code-bin: run the agents on this computer'
  'chromium: show pages agents make, when T3 Code has not downloaded a browser'
  'libnotify: say when an agent needs you'
  'wl-clipboard: paste pictures on Wayland'
  'xclip: paste pictures on X11'
  'xdg-utils: open links and files'
  'zenity: choose files in the shared browser'
)
provides=('blud')
conflicts=('blud')
options=('!debug' '!strip')
source=("$url/releases/download/v$pkgver/blud-$pkgver-linux-x86_64.tar.gz")

package() {
  cd "blud-$pkgver-linux-x86_64"

  install -Dm755 blud "$pkgdir/usr/lib/blud/blud"
  install -Dm755 install.sh "$pkgdir/usr/lib/blud/install.sh"
  install -Dm755 lib/libwgpu_native.so "$pkgdir/usr/lib/blud/lib/libwgpu_native.so"
  install -Dm644 -t "$pkgdir/usr/lib/blud/fonts" fonts/*.ttf
  install -Dm644 -t "$pkgdir/usr/lib/blud/sounds" sounds/*.wav
  install -Dm644 -t "$pkgdir/usr/lib/blud/plates" plates/plates.js
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/blud/blud "$pkgdir/usr/bin/blud"

  install -Dm644 blud.desktop "$pkgdir/usr/share/applications/blud.desktop"
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/blud.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" licenses/*.txt
}
sha256sums=('12be6d8e453c7817f5b78206c3f710a05106074793e45326a18c5b1b0e0f7b2b')
