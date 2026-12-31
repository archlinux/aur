# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.12.6
pkgrel=1
pkgdesc='Local-first task and workflow manager with command-line and terminal interfaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd')
checkdepends=('jq')
provides=("mcbtodo=$pkgver" 'mcbtodo-workspace-ipc-13-segments-v2.plan-set-v2.vault-v1.errors-v1')
conflicts=('mcbtodo')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-linux-aarch64.tar.gz")
sha256sums_x86_64=('88fa9092257cf2500c84ec0ab5c678129ccaaf30a60524ca0ecbcdc7103c1418')
sha256sums_aarch64=('d987db22c43ecae8a5ee7a8cec288d79218586fd8f3d3395e5327b34f784d892')

check() {
  cd "$srcdir/usr/bin"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  ./mcbtodo --build-info | jq -e --arg version "$pkgver" \
    '. == {program:"mcbtodo",version:$version,workspace_ipc:13,workspace_contract:"segments-v2.plan-set-v2.vault-v1.errors-v1"}' >/dev/null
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
