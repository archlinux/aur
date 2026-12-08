# Maintainer: escape0707 <tothesong at gmail dot com>
pkgname=vite-plus-bin
pkgver=1.9.0
pkgrel=1
pkgdesc='The Unified Toolchain for the Web'
arch=('x86_64')
url='https://viteplus.dev'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('npm')
provides=("vite-plus=$pkgver")
conflicts=('vite-plus')
options=('!strip' '!debug')
source=(
  'package.json'
  'package-lock.json'
  "https://registry.npmjs.org/@voidzero-dev/vite-plus-cli-linux-x64-gnu/-/vite-plus-cli-linux-x64-gnu-$pkgver.tgz"
)
sha256sums=('b02f9227b56a77af9497ffbf9e801c03a7aa82e1c541b0f2a9b18aa61f3b20db'
            '4a1e2d93604be56ba5e543ee4dcc371c4ca72b81eb1d1620d5ab0d7c65ddae55'
            'aef4c9f2aff3f45ad215f7286028867f3d971f99462634ae321be8d284edee09')

prepare() {
  npm ci --cache "$srcdir/npm-cache" \
    --omit=dev --ignore-scripts --no-audit --no-fund
}

package() {
  install -Dm755 package/vp "$pkgdir/usr/lib/vite-plus/bin/vp"
  cp -a node_modules "$pkgdir/usr/lib/vite-plus/"
  # flatted ships a separate Python implementation; Vite+ uses its JS export.
  rm -r "$pkgdir/usr/lib/vite-plus/node_modules/flatted/python"

  install -d "$pkgdir/usr/bin"
  local cmd
  for cmd in vp vpr vpx; do
    ln -s ../lib/vite-plus/bin/vp "$pkgdir/usr/bin/$cmd"
  done

  install -Dm644 node_modules/vite-plus/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
