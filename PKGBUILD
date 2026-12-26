# shellcheck shell=bash
# -*- sh -*-

# Maintainer: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>

pkgname='fastgron-git'
_pkgname='fastgron'
pkgdesc='High-performance JSON to GRON (greppable, flattened JSON) converter (development version)'
pkgver=0.7.7.r15.gfce9149
pkgrel=1
url='https://github.com/adamritter/fastgron'
arch=('aarch64' 'x86_64')
license=('MIT')
makedepends=('cmake' 'git')
depends=('glibc' 'libcurl.so' 'libgcc' 'libstdc++')
provides=("$_pkgname")
conflicts=("${provides[@]}")
noextract=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"

  git describe --long | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//g'
}

prepare() {
  git clean -dfx "$_pkgname"

  export CFLAGS="$CFLAGS -DNDEBUG"
  export CXXFLAGS="$CXXFLAGS -DNDEBUG"

  export CMAKE_POLICY_VERSION_MINIMUM=3.8
  cmake -B build -S "$_pkgname" \
        -DCMAKE_BUILD_TYPE='None' \
        -DCMAKE_INSTALL_PREFIX='/usr' \
        -Wno-dev
}

build() {
  cmake --build build
}

check() {
  make -C build test
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  install -Dm0644 "$_pkgname/GRON.md"   "$pkgdir/usr/share/doc/$pkgname/GRON.md"
  install -Dm0644 "$_pkgname/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm0644 "$_pkgname/LICENSE"   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  for _dir in doc licenses; do
    cd "$pkgdir/usr/share/$_dir" && ln -sr "$pkgname" "$_pkgname"
  done
}

# eof
