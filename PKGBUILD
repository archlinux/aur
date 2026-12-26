# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.10.1
pkgrel=1
pkgdesc='Local-first task and workflow manager with command-line and terminal interfaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd')
checkdepends=('jq')
provides=("mcbtodo=$pkgver" 'mcbtodo-workspace-ipc-9')
conflicts=('mcbtodo')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-linux-aarch64.tar.gz")
sha256sums_x86_64=('7bf1c51455548954a808ce8c68c91ad4a62518f4369fdcaede0405396aba1815')
sha256sums_aarch64=('c729d30c37a7e6b37b6b00c9a98b7fc3275725cb1390074589b01c4b4d4c48e5')

check() {
  cd "$srcdir/usr/bin"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  ./mcbtodo --build-info | jq -e --arg version "$pkgver" \
    '. == {program:"mcbtodo",version:$version,workspace_ipc:9}' >/dev/null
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
