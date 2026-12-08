# Maintainer: Jonas Leder
# Builds the app from the latest master. Published to the AUR by CI whenever this file changes;
# the version is computed from git by pkgver(), so there is nothing to bump here.
pkgname=s3-browser-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='Cross-platform S3 browser (built from the latest master)'
arch=('x86_64')
url='https://jonasled.dev/jonasled/s3-browser'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3')
optdepends=('org.freedesktop.secrets: keep secret keys in the system keychain')
makedepends=('git' 'rust' 'nodejs' 'pnpm' 'pkgconf')
provides=('s3-browser')
conflicts=('s3-browser')
options=('!strip' '!lto')
source=("$pkgname::git+$url.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  if v=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s' "$v" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' src-tauri/Cargo.toml | head -1)" \
      "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$pkgname"
  export CI=true # pnpm: never prompt
  pnpm install --frozen-lockfile
  pnpm tauri build --no-bundle
}

package() {
  cd "$pkgname"
  install -Dm755 src-tauri/target/release/s3-browser "$pkgdir/usr/bin/s3-browser"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/s3-browser.png"
  install -Dm644 packaging/aur/s3-browser.desktop "$pkgdir/usr/share/applications/s3-browser.desktop"
}
