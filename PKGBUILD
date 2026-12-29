# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt nib binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-nib-bin
_app=nib
pkgver=0.2.3
pkgrel=1
pkgdesc="A minimal code editor with Vim keys, made to review the code your AI agent writes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'ripgrep')
optdepends=('git: change marks, blame, diffs and the git graph'
            'wl-clipboard: share the clipboard on Wayland'
            'xclip: share the clipboard on X11')
provides=('soroi-nib')
conflicts=('soroi-nib')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f5eba00f0a60c449a7d56214d17f4274ee2af761c703ef269b6423aa11d7889f')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 nib "$pkgdir/usr/bin/nib"
  install -Dm644 nib.desktop "$pkgdir/usr/share/applications/nib.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/nib-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/nib.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/nib.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/nib-256.png "$pkgdir/usr/share/pixmaps/nib.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
