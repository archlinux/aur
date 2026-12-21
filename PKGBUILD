# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.8.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with command-line and terminal interfaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd')
checkdepends=('jq')
provides=("mcbtodo=$pkgver" 'mcbtodo-workspace-ipc-4')
conflicts=('mcbtodo')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-linux-aarch64.tar.gz")
sha256sums_x86_64=('900be55f9fe7f16b88ab0acd046f21d06295e4ca178ad9e088be817dbc457218')
sha256sums_aarch64=('a12568a2b50f72528ac1e32e803a4d93f6dfae04bc318943db166758d58b6a0c')

check() {
  cd "$srcdir/usr/bin"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  ./mcbtodo --build-info | jq -e --arg version "$pkgver" \
    '. == {program:"mcbtodo",version:$version,workspace_ipc:4}' >/dev/null
  ./mcbtodo serve --help >/dev/null
}

package() {
  cd "$srcdir"
  install -Dm755 usr/bin/mcbtodo "$pkgdir/usr/bin/mcbtodo"
  local file
  for file in usr/lib/systemd/user/mcbtodo-daemon.service \
              usr/share/licenses/mcbtodo/{LICENSE,third-party-notices.md}; do
    install -Dm644 "$file" "$pkgdir/$file"
  done
  install -d "$pkgdir/usr/share/doc/mcbtodo"
  printf '%s\n' "$pkgver" > "$pkgdir/usr/share/doc/mcbtodo/version"
}
