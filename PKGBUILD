# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt earshot binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-earshot-bin
_app=earshot
pkgver=0.2.1
pkgrel=1
pkgdesc="A clean volume control for PipeWire and PulseAudio, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libpulse')
optdepends=('pipewire-pulse: use it with PipeWire')
provides=('soroi-earshot')
conflicts=('soroi-earshot' 'earshot')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2d0bc84b5e395d4afe2bac03f2066d04ae3e9a840078ca8e533b8a0344b8efd8')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 earshot "$pkgdir/usr/bin/earshot"
  install -Dm644 earshot.desktop "$pkgdir/usr/share/applications/earshot.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/earshot-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/earshot.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/earshot.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/earshot-256.png "$pkgdir/usr/share/pixmaps/earshot.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
