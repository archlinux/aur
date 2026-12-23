# Maintainer: HttpAnimations
pkgname=devinorium-server
_pkgname=devinorium
pkgver=0.127.0
pkgrel=1
pkgdesc="Self-hosted web UI for AI coding agents - server"
arch=('x86_64')
url="https://gitlab.com/HttpAnimations/devinorium"
license=('AGPL-3.0-only')
options=('!lto')
depends=('glibc' 'gcc-libs' 'git')
makedepends=('cargo' 'git' 'unzip' 'zip' 'curl')
optdepends=('openssh: clone repositories over SSH')
backup=('etc/devinorium/devinorium.env')
_flutterver=3.47.7
source=("devinorium-v$pkgver.tar.gz::https://github.com/justacalico/devinorium/releases/download/v$pkgver/devinorium-v$pkgver-source.tar.gz"
        "flutter_linux_${_flutterver}-stable.tar.xz::https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_flutterver}-stable.tar.xz"
        "devinorium.service"
        "devinorium.sysusers"
        "devinorium.env")
sha256sums=('dd4fcdb0b9c4d352a0ae0617ef2b74b56b5ab3b551627cd1ad5aad447c2657d5'
            'af7455f540df951184c7953fbe3cf884766e7541dacf8571f9f582db03dd6230'
            'SKIP'
            'SKIP'
            'SKIP')

build() {
  export PATH="$srcdir/flutter/bin:$PATH"
  export PUB_CACHE="$srcdir/pub-cache"
  export CARGO_HOME="$srcdir/cargo-home"
  flutter config --no-analytics >/dev/null 2>&1 || true
  flutter precache --web >/dev/null

  cd "$_pkgname-$pkgver/flutter"
  flutter pub get
  flutter build web --release --wasm
  rm -rf build/web/canvaskit

  rm -rf ../frontend/dist
  mkdir -p ../frontend/dist
  cp -r build/web/. ../frontend/dist/

  cd ..
  cargo build --release --locked
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 target/release/devinorium "$pkgdir/usr/bin/devinorium-server"
  install -Dm644 "$srcdir/devinorium.service" "$pkgdir/usr/lib/systemd/system/devinorium.service"
  install -Dm644 "$srcdir/devinorium.sysusers" "$pkgdir/usr/lib/sysusers.d/devinorium.conf"
  install -Dm600 "$srcdir/devinorium.env" "$pkgdir/etc/devinorium/devinorium.env"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
