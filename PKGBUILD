# Maintainer: Daniel M. Capella <polyzen@archlinux.org>
# Contributor: Severen Redwood <me@severen.dev>
# Contributor: Tomasz Jakub Rup <tomasz.rup@gmail.com>

_bootstrap=1
pkgname=pnpm
pkgver=12.8.2
pkgrel=1
pkgdesc='Fast, disk space efficient package manager'
arch=(any)
url=https://pnpm.io
license=(MIT)
depends=(node-gyp)
makedepends=(git rust)
(( _bootstrap == 0 )) && makedepends+=(pnpm npm python)
source=("git+https://github.com/$pkgname/$pkgname.git#tag=v$pkgver?signed")
if (( _bootstrap == 1 )); then
  source+=("pnpm-linux-x64-v$pkgver.tar.gz::https://github.com/pnpm/pnpm/releases/download/v$pkgver/pnpm-linux-x64.tar.gz")
  noextract=("pnpm-linux-x64-v$pkgver.tar.gz")
fi
b2sums=('8fcf056f5188a2c1bf340f0dee67e9ceb2b7874e2c6d730f16362343a07b13003a1fdbb83e1a1d03c83bfc387632e610bde4698bd9b4547c026ffbc90f39a0c1'
        '00d5d3498ddffc3e1092298a49fe7cb028f0d338be07923a8679cab1a198efd68a68293f8d8fb94a03cf494a3a8e04c4f59d1ebb8c0f1106775788ed75a8b6f5')
validpgpkeys=(7B74D1299568B586BA9962B5649E4D4AF74E7DEC) # Zoltan Kochan <z@kochan.io>

prepare() {
  if (( _bootstrap == 1 )); then
    mkdir tmp
    bsdtar xf pnpm-linux-x64-v$pkgver.tar.gz -C tmp
    ln -sr tmp/pn{pm,}
    # pnx/pnpx are just `pnpm dlx`; wrap them so nothing falls through to the system pnpm
    for bin in pnx pnpx; do
      printf '#!/bin/sh\nexec "%s/tmp/pnpm" dlx "$@"\n' "$srcdir" > tmp/$bin
      chmod +x tmp/$bin
    done
    export PATH="$srcdir/tmp:$PATH"
  fi

  cd $pkgname/${pkgname}11/$pkgname
  pnpm install --frozen-lockfile

}

build() {
  if (( _bootstrap == 1 )); then
    export PATH="$srcdir/tmp:$PATH"
  fi

  cd $pkgname/${pkgname}11/$pkgname
  pnpm run compile
}

package() {
  local mod_dir=/usr/lib/node_modules/$pkgname

  install -d "$pkgdir"/{usr/bin,$mod_dir/dist}
  ln -s $mod_dir/bin/$pkgname.mjs "$pkgdir"/usr/bin/$pkgname
  ln -s $mod_dir/bin/$pkgname.mjs "$pkgdir"/usr/bin/pn
  ln -s $mod_dir/bin/pnpx.mjs "$pkgdir"/usr/bin/pnpx
  ln -s $mod_dir/bin/pnpx.mjs "$pkgdir"/usr/bin/pnx

  cd $pkgname/${pkgname}11/$pkgname
  cp -r bin package.json "$pkgdir"/$mod_dir
  install -Dt "$pkgdir"/usr/share/licenses/$pkgname LICENSE
  cd dist
  cp -r $pkgname.mjs pnpmrc templates worker.js "$pkgdir"/$mod_dir/dist
}
