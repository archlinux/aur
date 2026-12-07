# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-mail
pkgver=0.2.1
pkgrel=2
pkgdesc='Mail client for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-mail'
license=('GPL-3.0-only')
options=('!lto')
depends=(
  'ca-certificates'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'openssl'
  'zlib'
)
makedepends=(
  'cargo'
  'clang'
  'git'
  'just'
  'pkgconf'
)
conflicts=('cosmic-ext-mail-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
source_x86_64=('libmozjs-x86_64.tar.gz::https://github.com/servo/mozjs/releases/download/mozjs-sys-v153.6.0-1/libmozjs-x86_64-unknown-linux-gnu.tar.gz')
source_aarch64=('libmozjs-aarch64.tar.gz::https://github.com/servo/mozjs/releases/download/mozjs-sys-v153.6.0-1/libmozjs-aarch64-unknown-linux-gnu.tar.gz')
sha256sums=('e61ed80dddf24747adea6dd5b01e47f9ee84fd9baefd455a39c34284042a6549')
sha256sums_x86_64=('4b08d48e98839e058c6523ed103f7874874acfa57a1d54ef93cadc21e7168f37')
sha256sums_aarch64=('69808fce029a3751079892fa1c103776d8c29da6395a03e63f5fa039259780a6')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"

  # Upstream ships an empty MimeType=, so the app is never registered for
  # `mailto:` and COSMIC Settings only offers other handlers (e.g. Firefox).
  # Drop this patch once fixed upstream (issue / PR):
  # https://github.com/cosmic-ext-orbit/cosmic-ext-mail/issues/12
  # https://github.com/cosmic-ext-orbit/cosmic-ext-mail/pull/13
  sed -i '/^MimeType=/d' resources/app.desktop
  printf 'MimeType=x-scheme-handler/mailto;\n' >> resources/app.desktop
}

build() {
  cd "$pkgname-$pkgver"
  # Use the prebuilt SpiderMonkey archive instead of building it from source.
  export MOZJS_ARCHIVE="$srcdir/libmozjs-$CARCH.tar.gz"
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cosmic-ext-mail "$pkgdir/usr/bin/cosmic-ext-mail"
  install -Dm644 target/xdgen/app.desktop "$pkgdir/usr/share/applications/dev.edfloreshz.Mail.desktop"
  install -Dm644 target/xdgen/app.metainfo.xml "$pkgdir/usr/share/appdata/dev.edfloreshz.Mail.metainfo.xml"
  install -Dm644 resources/icons/hicolor/scalable/apps/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.edfloreshz.Mail.svg"
}
