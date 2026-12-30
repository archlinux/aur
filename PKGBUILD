# Maintainer: Verdictan <support@verdictan.com>
pkgname=verdictan-sdk
pkgver=0.1.2
pkgrel=1
pkgdesc='C and C++ clients for the Verdictan gateway and control-plane API'
arch=('x86_64' 'aarch64')
url='https://verdictan.com/docs/api/'
license=('MIT')
depends=('curl' 'glibc')
source=("verdictan-sdk-$pkgver.tar.gz::https://github.com/verdictan/sdk/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7b6c13cdb3eef32252329865902023121aec2ec4e5d4f742ddd254caa2e28db3')

build() {
  cd "sdk-$pkgver"
  cc $CPPFLAGS $CFLAGS -std=c11 -fPIC -shared c/verdictan.c c/bindings.c $LDFLAGS -Wl,-soname,libverdictan.so.0 -lcurl -o libverdictan.so.0
  ln -sf libverdictan.so.0 libverdictan.so
  sed 's|../c/verdictan.h|verdictan.h|' cpp/verdictan.hpp > verdictan.hpp
}

check() {
  cd "sdk-$pkgver"
  echo '#include "verdictan.hpp"
int main() {
  try { verdictan::Client("invalid","test").agents(); }
  catch (const std::runtime_error&) { return 0; }
  return 1;
}' | c++ -std=c++11 -Ic -x c++ - -L. -lverdictan -lcurl -o smoke
  LD_LIBRARY_PATH=. ./smoke
}

package() {
  cd "sdk-$pkgver"
  install -Dm755 libverdictan.so.0 -t "$pkgdir/usr/lib"
  ln -s libverdictan.so.0 "$pkgdir/usr/lib/libverdictan.so"
  install -Dm644 c/verdictan.h verdictan.hpp -t "$pkgdir/usr/include"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
