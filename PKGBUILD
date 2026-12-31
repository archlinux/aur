# Maintainer: TheWeirdDev  <alireza6677 at gmail dot com>
pkgname=opencode-add-provider
pkgver=0.1.0
pkgrel=1
pkgdesc='Interactive helper that adds OpenAI-compatible providers to the OpenCode config'
arch=('any')
url='https://github.com/TheWeirdDev/opencode-add-provider'
license=('GPL-3.0-only' 'MIT')
depends=('nodejs>=22')
# The only dependency, in the version that pnpm-lock.yaml pins.
_jsonc=3.3.1
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://registry.npmjs.org/jsonc-parser/-/jsonc-parser-$_jsonc.tgz")
noextract=("jsonc-parser-$_jsonc.tgz")
sha512sums=('9097426dffdc7689754a1ed433cbb1a474cbf438acdbd867d63b648d8d17397238a594de6857457455f2f3f9f638a06504f94fd7ea8ae41fe4fc22ac466daf69'
            '1d4807eb92b27a3ad414fbc714f6ea398d2bb058a9dc1a39c1be2782f762d44a426165100c2e55f98ee6670b3e0cb92be0cfffcd02686a7bb548ffbcec3bf5a1')

prepare() {
  cd "$pkgname-$pkgver"
  grep -q "jsonc-parser@$_jsonc:" pnpm-lock.yaml
  mkdir -p node_modules/jsonc-parser
  bsdtar -xf "$srcdir/jsonc-parser-$_jsonc.tgz" -C node_modules/jsonc-parser --strip-components=1
  # Do not pick up another Node.js from PATH, such as an older one from a version manager.
  sed -i '1s|.*|#!/usr/bin/node|' bin/opencode-add-provider.mjs
}

check() {
  cd "$pkgname-$pkgver"
  /usr/bin/node --test test/*.test.mjs
}

package() {
  cd "$pkgname-$pkgver"
  local lib=/usr/lib/$pkgname
  install -d "$pkgdir$lib" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership,mode bin src node_modules package.json "$pkgdir$lib"
  chmod 755 "$pkgdir$lib/bin/$pkgname.mjs"
  ln -s "$lib/bin/$pkgname.mjs" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 node_modules/jsonc-parser/LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.jsonc-parser"
}
