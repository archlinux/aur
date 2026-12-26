# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.10.0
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
sha256sums_x86_64=('d762b21d5784b3f4d5aa1156dcb1b48c2a26c7428ed16956f8cd8fc2b6d515e8')
sha256sums_aarch64=('4b57e58ac4b66124f4c81fe1e000fb419fe04a7e9ac407e4f9874fd55dfec300')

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
