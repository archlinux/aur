# Maintainer: antlis <antlis@protonmail.com>
# Installs the prebuilt Linux binary from the GitHub release (no compiling).
pkgname=gputube-bin
_name=gputube
pkgver=0.53.32
pkgrel=1
pkgdesc='Lightweight, configurable YouTube desktop client: GPUI, embedded mpv, yt-dlp (prebuilt binary)'
arch=('x86_64')
url='https://github.com/antlis/gputube'
license=('AGPL-3.0-only')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'vulkan-driver' 'mpv' 'yt-dlp' 'deno' 'gtk3' 'webkit2gtk-4.1'
         'gstreamer' 'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad' 'gst-libav')
# The package was unbloated-youtube-bin before 0.34.0 and unbloatedtube-bin before the GPUTube
# rename; both are now transitional packages that depend on this one, so don't conflict with them.
provides=("$_name" 'unbloatedtube' 'unbloated-youtube')
conflicts=("$_name")
options=('!strip')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz")
sha256sums=('d99bcbca581dbc13e929b7d58f43f01eb2f019e853ad721416e0bc3ce2933156')

package() {
  cd "$_name-$pkgver-x86_64-linux"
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
