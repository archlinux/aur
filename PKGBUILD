# Maintainer: Fermín Olaiz <fermin@olaiz.net>
pkgname=actual-ai
pkgver=3.4.1
pkgrel=1
pkgdesc="Automatic classification of transactions for Actual Budget using AI (OpenAI, Anthropic, Gemini, Ollama)"
arch=('x86_64' 'aarch64' 'riscv64')
url="https://github.com/sakowicz/actual-ai"
license=('MIT')
depends=('nodejs>=22' 'glibc' 'libgcc' 'libstdc++')
makedepends=('npm' 'node-gyp' 'python')
backup=('etc/actual-ai/actual-ai.env')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        "$pkgname.service"
        "$pkgname.sysusers"
        "$pkgname-datadir.patch"
        "$pkgname-env.patch")
sha256sums=('0fe9768547ebd623f703ac08d4eb7a6336562ebcb42ba85fd7e84ce30cb5b37f'
            'f51d2e9fc654f110ebd8e59005dabb0b2f045842957345c437b8a1346d5bb7dd'
            '08c9a00c3b89a18de3c11fbd7fb74d1f1cc2a50bc204a6f9c402ae96444c0b1a'
            'b65af50c95732b25c94cb2f868743833ecb529086a73510b48c09ae3d9729b9f'
            'a7132c0785d862a247e50c93a336feca03bbd21bc702771d437736a9cc2b5785')

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 --fuzz=0 -i "$srcdir/$pkgname-datadir.patch"
  patch -Np1 --fuzz=0 -i "$srcdir/$pkgname-env.patch"
  npm pkg set --json allowScripts.better-sqlite3=true
  npm ci --omit=dev --cache "$srcdir/npm-cache"
}

build() {
  cd "$pkgname-$pkgver"
  npm run build

  # Build better-sqlite3 from source instead of shipping its bundled prebuilds;
  # without prebuilds/ it loads build/Release/better_sqlite3.node
  cd node_modules/better-sqlite3
  node-gyp rebuild --release --force_build=1
  rm -r prebuilds
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -r dist node_modules package.json "$pkgdir/usr/lib/$pkgname/"
  rm -r "$pkgdir/usr/lib/$pkgname/dist/tests"
  mkdir "$pkgdir/usr/lib/$pkgname/src"
  cp -r src/templates "$pkgdir/usr/lib/$pkgname/src/"

  install -Dm640 .env.example "$pkgdir/etc/actual-ai/actual-ai.env"
  install -Dm644 "$srcdir/$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"
  install -Dm644 "$srcdir/$pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # Only the addon is needed at runtime; the sources stay in $srcdir for the debug package
  cd "$pkgdir/usr/lib/$pkgname/node_modules/better-sqlite3"
  rm -r deps src
  find build -mindepth 1 -not -path build/Release -not -path build/Release/better_sqlite3.node -delete
}
