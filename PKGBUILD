# Maintainer: Fermín Olaiz <fermin@olaiz.net>
pkgname=actual-ai
pkgver=3.3.4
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
        "$pkgname.tmpfiles"
        "$pkgname-datadir.patch")
sha256sums=('283b18dab974944a799995eec9a633ae56dc5ad92cfb532ac6830da3e039ffd8'
            'efbb2dd53c2306c2c66c8f8e5a5cfd1b6a1f9ab2965e3a642f54df6c4dec1968'
            '2c8eea7b53a943d47caf6ccaf46a64dd42dea275b1f79e0277001480e48e1493'
            '9e9b35a86c0aa805fc75ba5d00513630bf1cc2079b727979a586cbc94b890ebf'
            'b65af50c95732b25c94cb2f868743833ecb529086a73510b48c09ae3d9729b9f')

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 --fuzz=0 -i "$srcdir/$pkgname-datadir.patch"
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
  rm -r prebuilds deps src
  find build -mindepth 1 -not -path build/Release -not -path build/Release/better_sqlite3.node -delete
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
  install -Dm644 "$srcdir/$pkgname.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
