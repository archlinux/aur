# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=test-definitions
pkgver=2026.09.02
pkgrel=1
pkgdesc="Linaro test definitions for LAVA, with test-runner to run them without LAVA"
arch=('any')
url="https://github.com/Linaro/test-definitions"
license=('GPL-2.0-only' 'GPL-3.0-only' 'ISC' 'MIT' 'LicenseRef-stream')
depends=('bash' 'python' 'python-pexpect' 'python-requests' 'python-yaml')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Linaro/test-definitions/archive/refs/tags/$pkgver.tar.gz"
        "test-runner-version-without-git.patch")
sha256sums=('92276e23a230c6e85ef9909d96459d83f50c9f808d7ef0bc09b336e6bc2857a7'
            '8348d9481bcb495771392e8571d1ef0e702968ffae11c34d1524fada20133dc9')

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 -i ../test-runner-version-without-git.patch
}

check() {
  grep -q TEST_DEFINITIONS_VERSION "$pkgname-$pkgver/automated/utils/test-runner.py"
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/share/$pkgname"
  cp -a automated manual plans "$pkgdir/usr/share/$pkgname/"
  cat > test-runner <<'WRAP'
#!/bin/sh
REPO_PATH=/usr/share/test-definitions
export REPO_PATH
TEST_DEFINITIONS_VERSION=@PKGVER@
export TEST_DEFINITIONS_VERSION
PATH="$REPO_PATH/automated/bin:$PATH"
exec python3 "$REPO_PATH/automated/utils/test-runner.py" "$@"
WRAP
  sed -i "s/@PKGVER@/$pkgver/" test-runner
  install -Dm755 test-runner "$pkgdir/usr/bin/test-runner"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  cp -a README.md docs/. "$pkgdir/usr/share/doc/$pkgname/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  cp -a COPYING COPYRIGHTS LICENSES "$pkgdir/usr/share/licenses/$pkgname/"
}
