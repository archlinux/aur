# Maintainer: Fermín Olaiz <fermin@olaiz.net>
pkgname=actual-ai
pkgver=3.0.1
pkgrel=1
pkgdesc="Automatic classification of transactions for Actual Budget using AI (OpenAI, Anthropic, Gemini, Ollama)"
arch=('any')
url="https://github.com/sakowicz/actual-ai"
license=('MIT')
depends=('nodejs>=20')
makedepends=('npm' 'typescript' 'node-gyp' 'python' 'git')
backup=('etc/actual-ai/actual-ai.env')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        "$pkgname.service"
        "$pkgname.sysusers"
        "$pkgname.tmpfiles")
sha256sums=('f54e20b8b0d7aa687b6fe56e89f65ad754843159bf6638f01ecb73249ea482df'
            '6febb119651336efcb8664a9677466cebadccd03cd783188866c8b889d981dbb'
            '2c8eea7b53a943d47caf6ccaf46a64dd42dea275b1f79e0277001480e48e1493'
            '9e9b35a86c0aa805fc75ba5d00513630bf1cc2079b727979a586cbc94b890ebf')

prepare() {
  cd "$pkgname-$pkgver"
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
  find build -mindepth 1 -not -path build/Release -not -path build/Release/better_sqlite3.node -delete
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -r dist node_modules package.json "$pkgdir/usr/lib/$pkgname/"
  mkdir "$pkgdir/usr/lib/$pkgname/src"
  cp -r src/templates "$pkgdir/usr/lib/$pkgname/src/"

  install -Dm640 .env.example "$pkgdir/etc/actual-ai/actual-ai.env"
  install -Dm644 "$srcdir/$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"
  install -Dm644 "$srcdir/$pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
  install -Dm644 "$srcdir/$pkgname.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
