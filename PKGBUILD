# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt matinee binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-matinee-bin
_app=matinee
pkgver=0.1.0
pkgrel=1
pkgdesc="A video and audio player: every format mpv plays, resume, subtitles and keyboard control (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'mpv')
optdepends=('ffmpeg: previews on the seek bar' 'yt-dlp: YouTube and other web video' 'zenity: the open file dialog')
provides=('soroi-matinee')
conflicts=('soroi-matinee')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('473147916463202435c75add1364b316ec6b3fecbbe5120b923a6bf7a04421b5')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 matinee "$pkgdir/usr/bin/matinee"
  install -Dm644 matinee.desktop "$pkgdir/usr/share/applications/matinee.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/matinee-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/matinee.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/matinee.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/matinee-256.png "$pkgdir/usr/share/pixmaps/matinee.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
