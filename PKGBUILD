# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt latch binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-latch-bin
_app=latch
pkgver=0.4.1
pkgrel=1
pkgdesc="A Wayland lock screen with a blurred wallpaper, a clock and a quote of the day (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libxkbcommon' 'wayland' 'pam' 'fontconfig')
optdepends=('polkit: password window for apps that need admin rights')
provides=('soroi-latch')
conflicts=('soroi-latch' 'latch')
backup=('etc/pam.d/latch')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('96e5cddbaa4b1a719fb162212d726a3b6f733cd298f68a0dd7b7c2a0be8a7e89')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 latch "$pkgdir/usr/bin/latch"
  install -Dm755 latch-agent "$pkgdir/usr/bin/latch-agent"
  # The release archive has no PAM file, so it is written here. Same as apps/latch/assets/pam.
  install -dm755 "$pkgdir/etc/pam.d"
  printf '# PAM configuration for the Latch lock screen.\nauth        include     login\n' > "$pkgdir/etc/pam.d/latch"
  install -Dm644 latch.desktop "$pkgdir/usr/share/applications/latch.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/latch-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/latch.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/latch.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
