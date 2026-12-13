# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=sourcemod-smjansson
_name=SMJansson
# Upstream's tags are jansson's version and a release of SMJansson for it (v2.15.1-2)
pkgver=2.15.1.2
pkgrel=1
_tag=v${pkgver%.*}-${pkgver##*.}
pkgdesc="SMJansson, a JSON extension of SourceMod (in the addons folder of sourcemod)"
arch=(x86_64)
url="https://github.com/davenonymous/SMJansson"
# GPL 3.0 with exceptions like SourceMod's, which the SMJansson authors grant for its code
# (LICENSE.txt)
license=(GPL-3.0-only LicenseRef-SMJansson-exception)
# The 32-bit and the 64-bit extension, for the servers of both architectures
depends=(glibc jansson lib32-gcc-libs lib32-glibc lib32-jansson libgcc sourcemod)
# The sources of the installed SourceMod, which it's built against
makedepends=(ambuild clang python sourcemod-src)
# Upstream's tests run with smrunner, compiled with SourceMod's compiler
checkdepends=(smrunner sourcemod-scripting)
source=("$_name-$_tag.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha512sums=('73aef5f79c2045b2990f2f9ad4c93715f0936ccfcafe77ba0da9438180b5ce8fdfb6b07f9c14cc13c89903bf74e8fd92dfa461b047106b5d2f4ce60584665178')
b2sums=('d07dc92acdfb02527b76ae86c961baf4617711a13005806088851e5cbf3ada86c3bafc6b467f9853311ebf89be8c3f8565034e2ee33816d0606df69c942b69f0')

prepare() {
  cd "$srcdir/$_name-${_tag#v}" || exit
  # Nothing bundled: jansson's sources and its configuration headers
  rm -r jansson jansson-config
}

build() {
  # Clang, like SourceMod's builds; position-independent code, which upstream only builds for
  # x86_64, so the 32-bit library has no text relocations
  export CC=clang CXX=clang++
  CFLAGS+=" -fPIC"

  mkdir -p "$_name-${_tag#v}/build"
  cd "$_name-${_tag#v}/build" || exit
  # The system's jansson (2.15.1, the version it bundles)
  python ../configure.py --enable-optimize --targets=x86,x86_64 --sm-path=/usr/src/sourcemod \
    --system-jansson
  ambuild
}

check() {
  # Upstream's tests of both include files, compiled against the built ones, run with the built
  # extensions in the 32-bit and the 64-bit runner, like the servers of both architectures
  cd "$_name-${_tag#v}" || exit
  local _package=build/package/addons/sourcemod _test _plugin _runner
  for _test in tests/test_*.sp; do
    _plugin="$srcdir/$(basename "$_test" .sp).smx"
    spcomp64 -i"$_package/scripting/include" -i/usr/lib/smrunner/share/include -o"$_plugin" "$_test"
    for _runner in smrunner smrunner64; do
      "$_runner" test "$_plugin" --extensions "$_package/extensions"
    done
  done
}

package() {
  # In the addons folder of sourcemod, as it uses no SDK: the extensions (the 64-bit one in x64/),
  # and the include files, as in upstream's package
  install -d "$pkgdir/usr/lib/sourcemod"
  cp -R --no-preserve=ownership "$srcdir/$_name-${_tag#v}/build/package/addons" "$pkgdir/usr/lib/sourcemod/"

  # The licence with the exceptions, and the GPL texts it refers to
  install -Dm644 "$srcdir/$_name-${_tag#v}/LICENSE.txt" "$srcdir/$_name-${_tag#v}"/licenses/GPLv{2,3}.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
