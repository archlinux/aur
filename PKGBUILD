# Maintainer: Kaarel <github.com/kaareloun>
# Builds matinee from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-matinee
_app=matinee
pkgver=0.1.0
pkgrel=1
pkgdesc="A video and audio player: every format mpv plays, resume, subtitles and keyboard control"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'mpv')
optdepends=('ffmpeg: previews on the seek bar' 'yt-dlp: YouTube and other web video' 'zenity: the open file dialog')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('a20b182da8314d551e127f4ed90dcbb7538cc34db83fcc50758e781de31a105e')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/matinee "$pkgdir/usr/bin/matinee"
  install -Dm644 apps/matinee/assets/matinee.desktop "$pkgdir/usr/share/applications/matinee.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/matinee/assets/icons/matinee-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/matinee.png"
  done
  install -Dm644 apps/matinee/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/matinee.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/matinee/assets/icons/matinee-256.png "$pkgdir/usr/share/pixmaps/matinee.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/matinee/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
