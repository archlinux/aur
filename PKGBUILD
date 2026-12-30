# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=grayscale-bin
pkgver=0.5.0
pkgrel=1
pkgdesc='Native Tailscale app with exit nodes, Mullvad, shared folders, services and notifications'
arch=('x86_64')
url='https://github.com/OneNoted/grayscale'
license=('MIT' 'OFL-1.1')
depends=(
  'fontconfig'
  'freetype2'
  'glibc'
  'harfbuzz'
  'hicolor-icon-theme'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'tailscale'
  'ttf-font'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'glib2: open links, files and folders'
  'openssh: open a terminal on another device'
  'xdg-terminal-exec: open a terminal on another device'
  'xdg-utils: open links and files without glib2'
)
provides=('grayscale')
conflicts=('grayscale')
options=('!debug')
source=("$url/releases/download/v$pkgver/grayscale-$pkgver-linux-x86_64.tar.gz")

package() {
  cd "grayscale-$pkgver-linux-x86_64"

  install -Dm755 dist/grayscale "$pkgdir/usr/lib/grayscale/grayscale"
  install -Dm644 -t "$pkgdir/usr/lib/grayscale/fonts" dist/fonts/*.ttf
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/grayscale/grayscale "$pkgdir/usr/bin/grayscale"

  install -Dm644 assets/grayscale.desktop "$pkgdir/usr/share/applications/grayscale.desktop"
  install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/grayscale.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" licenses/*.txt
}
sha256sums=('da3474ce4c2f058df2bf72b24eadcf40b6c0dd5bfdbd6a5a05e8b19873f1d818')
