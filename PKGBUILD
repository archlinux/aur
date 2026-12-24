# Maintainer: Paseo Bun contributors
pkgname=paseo-bun
pkgver=0.22.4
pkgrel=2
pkgdesc='Paseo desktop and daemon with native Bun AOT, Elysia, Tauri v2 and UI performance patches'
arch=('x86_64')
url='https://github.com/maci0/paseo-bun'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'openssl' 'zlib' 'git')
makedepends=('nodejs>=24' 'npm' 'rust' 'pkgconf')
optdepends=('openssh: SSH connections and Git remotes')
conflicts=('paseo-bun-bin')
options=('!strip' '!debug')
_commit=cda3e4eec40ed574ccb888ddc05d00378a14d4d6
_bunver=1.5.0
source=("paseo-bun-source::git+https://github.com/maci0/paseo.git#commit=${_commit}"
        "bun-${_bunver}-linux-x64-baseline.zip::https://github.com/oven-sh/bun/releases/download/bun-v${_bunver}/bun-linux-x64-baseline.zip")
sha256sums=('SKIP'
            '95e57eecbe15d4570b0353bad0e9eee33656c8a4e533aee867781adbe2da701d')

prepare() {
  export PATH="$srcdir/bun-linux-x64-baseline:$PATH"
  cd "$srcdir/paseo-bun-source"
  npm ci --ignore-scripts --no-audit --no-fund --allow-remote=root
  bun run postinstall
}

build() {
  export PATH="$srcdir/bun-linux-x64-baseline:$PATH"
  cd "$srcdir/paseo-bun-source"
  bun run build:desktop:bun
}

check() {
  export PATH="$srcdir/bun-linux-x64-baseline:$PATH"
  cd "$srcdir/paseo-bun-source"
  bun test scripts/linux-desktop.test.ts scripts/aot-module-path.test.ts scripts/trace-path.test.ts
  bun run test:bun
}

package() {
  local _bundle="$srcdir/paseo-bun-source/dist/paseo-bun"
  install -dm755 "$pkgdir/usr/lib/paseo-bun" "$pkgdir/usr/bin"
  cp -a "$_bundle/." "$pkgdir/usr/lib/paseo-bun/"
  ln -s ../lib/paseo-bun/paseo-bun "$pkgdir/usr/bin/paseo-bun"
  ln -s ../lib/paseo-bun/paseo-bun-desktop "$pkgdir/usr/bin/paseo-bun-desktop"
  install -Dm644 "$_bundle/share/applications/sh.paseo.bun.desktop" "$pkgdir/usr/share/applications/sh.paseo.bun.desktop"
  install -Dm644 "$_bundle/share/icons/hicolor/256x256/apps/sh.paseo.bun.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/sh.paseo.bun.png"
  install -Dm644 "$_bundle/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
