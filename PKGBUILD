# shellcheck shell=bash
# -*- mode: sh -*-

# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>

pkgname=yarr
pkgdesc='Yet Another RSS Reader: Self-hosted, web-based feed aggregator'
pkgver=3.0
pkgrel=1
url='https://github.com/nkanaev/yarr'
arch=(x86_64 armv7h aarch64)
license=(MIT)
depends=(glibc)
makedepends=(git go npm)
changelog="$pkgname.changelog"
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        001-makefile.patch)
sha256sums=('096d96ec003606bf58dd21ce3b36505d9abedbd9f1d27ab0f2e425f900eaafb4'
            'cd9d153a2888f2e7a68785f2c19bb0246e92077f2bfab3f268309bb86be28de2')

_githash=1fe1afe

prepare() {
  cd "$pkgname-$pkgver"

  patch -p1 < "$srcdir/001-makefile.patch"
  go mod download -modcacherw
  npm ci
}

build(){
  cd "$pkgname-$pkgver"

  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=vendor -modcacherw'

  env GITHASH="$_githash" VERSION="$pkgver" make host
}

check() {
  cd "$pkgname-$pkgver"
  make test
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm0755 -t "$pkgdir/usr/bin" out/yarr
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/" readme.md
  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" license
  cp -a doc/* "$pkgdir/usr/share/doc/$pkgname/"
}

# eof
