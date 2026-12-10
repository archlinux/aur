# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=xberg
pkgname=xberg-bin
pkgver=1.5.5
pkgrel=1
pkgdesc="Command-line interface for Xberg document intelligence (OCR and text extraction)"
arch=('x86_64' 'aarch64')
url="https://github.com/xberg-io/xberg"
license=('MIT')
depends=('libgcc' 'libstdc++')
provides=("xberg=$pkgver")
conflicts=('xberg' 'kreuzberg' 'kreuzberg-bin')
replaces=('kreuzberg-bin')
options=('!debug')
# Upstream dropped the x86_64 gnu asset in 1.5.5. The musl bundle is fully
# self-contained (its own loader/libc plus bundled libraries), so it runs
# unchanged on glibc systems.
source_x86_64=("xberg-cli-$pkgver-x86_64.tar.gz::https://github.com/xberg-io/$_pkgname/releases/download/v$pkgver/xberg-cli-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("xberg-cli-$pkgver-aarch64.tar.gz::https://github.com/xberg-io/$_pkgname/releases/download/v$pkgver/xberg-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3d374462e028eb389ac6b9cd93fb8f461e534ebbf23dae0fc9e304af8881d1ca')
sha256sums_aarch64=('4b88b146bc8cb6653e2cc78e8e98aa4ae247ff14176a560d65e2754f3e4fd08a')

prepare() {
  cd "$srcdir"
  ./xberg-cli-*-unknown-linux-*/xberg completions bash > completions.bash
  ./xberg-cli-*-unknown-linux-*/xberg completions zsh > completions.zsh
  ./xberg-cli-*-unknown-linux-*/xberg completions fish > completions.fish
}

package() {
  cd "$srcdir"
  local _d="$(echo xberg-cli-*-unknown-linux-*)"

  # Ship the upstream tree as-is: gnu builds put the binary and libraries side
  # by side, musl builds keep a lib/ subdirectory plus a launcher script that
  # locates its bundled loader relative to its own path.
  install -d "$pkgdir/usr/lib/xberg"
  cp -a "$_d"/. "$pkgdir/usr/lib/xberg/"

  install -d "$pkgdir/usr/bin"
  if [[ "$_d" == *musl ]]; then
    # The musl launcher derives its lib dir from $0, so a symlink would leak
    # /usr/bin as the script dir — exec the real script via a wrapper instead.
    printf '#!/bin/sh\nexec /usr/lib/xberg/xberg "$@"\n' > "$pkgdir/usr/bin/xberg"
    chmod 755 "$pkgdir/usr/bin/xberg"
  else
    ln -s /usr/lib/xberg/xberg "$pkgdir/usr/bin/xberg"
  fi

  install -Dm644 completions.bash "$pkgdir/usr/share/bash-completion/completions/xberg"
  install -Dm644 completions.zsh "$pkgdir/usr/share/zsh/site-functions/_xberg"
  install -Dm644 completions.fish "$pkgdir/usr/share/fish/vendor_completions.d/xberg.fish"

  install -Dm644 "$_d/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$_d/THIRD_PARTY_LICENSES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
}
