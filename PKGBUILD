# Maintainer: Hamza Abdelmoumene <250554870+hamza-abdelmoumene@users.noreply.github.com>
pkgname=installproof
pkgver=0.2.0
pkgrel=1
pkgdesc="Verify published CLI installs (PyPI, npm, crates.io, AUR, GitHub Releases) in clean containers"
arch=('any')
url="https://github.com/hamza-abdelmoumene/installproof"
license=('MIT')
depends=('nodejs>=22' 'docker')
optdepends=('git: detect the release tag and the repository to check')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('933a3181cc0f5fb9db47a5556dee0ae43f07bbfb0235c0ca26c2f7b2e8c12569')

check() {
  cd "$pkgname-$pkgver"
  # The suite uses a stand-in for Docker.
  node --test
}

package() {
  cd "$pkgname-$pkgver"
  local lib="$pkgdir/usr/lib/node_modules/$pkgname"
  install -Dm644 package.json "$lib/package.json"
  install -Dm644 -t "$lib/src" src/*
  chmod 755 "$lib/src/cli.js"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/node_modules/$pkgname/src/cli.js" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/*.md
  cp -r examples "$pkgdir/usr/share/doc/$pkgname/examples"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
