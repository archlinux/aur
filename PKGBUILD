# Maintainer: antlis <antlis@protonmail.com>
# Installs the prebuilt Linux binary from the GitHub release (no compiling).
pkgname=gputube-bin
_name=gputube
pkgver=0.60.0
pkgrel=1
pkgdesc='Lightweight, configurable YouTube desktop client: GPUI, embedded mpv, yt-dlp (prebuilt binary)'
arch=('x86_64')
url='https://github.com/antlis/gputube'
license=('AGPL-3.0-only')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'vulkan-driver' 'mpv' 'yt-dlp' 'deno')
# The package was unbloated-youtube-bin before 0.34.0 and unbloatedtube-bin before the GPUTube
# rename; both are now transitional packages that depend on this one, so don't conflict with them.
provides=("$_name" 'unbloatedtube' 'unbloated-youtube')
conflicts=("$_name")
options=('!strip')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz")
sha256sums=('364640e1d3d696f7e1b7664f3100cbf7f766e1308951ef6c632af7a88be2506a')

package() {
  cd "$_name-$pkgver-x86_64-linux"
  install -Dm755 sabr-probe "$pkgdir/usr/bin/sabr-probe"
  install -Dm644 sabr-probe.LICENSE "$pkgdir/usr/share/licenses/$pkgname/sabr-probe.LICENSE"
  install -Dm755 "$_name" "$pkgdir/usr/bin/$_name"
  # Old command names, so key bindings and scripts keep working.
  ln -s "$_name" "$pkgdir/usr/bin/ubt"
  ln -s "$_name" "$pkgdir/usr/bin/unbloatedtube"
  ln -s "$_name" "$pkgdir/usr/bin/unbloated-youtube"
  install -Dm644 "$_name.desktop" "$pkgdir/usr/share/applications/$_name.desktop"
  install -Dm644 "$_name.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_name.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
