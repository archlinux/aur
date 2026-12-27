# Maintainer: Alexander Pohl <alex@ahpohl.com>

pkgbase=libfronius
pkgname=('libfronius' 'libfronius-docs')
pkgver=1.4.3
pkgrel=2
arch=('x86_64' 'aarch64')
url="https://github.com/ahpohl/libfronius"
license=('MIT')
makedepends=('cmake' 'git' 'doxygen' 'pkgconf' 'libmodbus')
checkdepends=('catch2')
source=("$pkgname-$pkgver::git+https://github.com/ahpohl/libfronius.git#tag=v${pkgver}")
sha256sums=('916270d1210576e73024900fcaeef67a2ba5c400c012f945f4707d040675f008')

build() {
  cd "$srcdir/$pkgbase-$pkgver"
  cmake -B build -S . \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build

  # Generate Doxygen docs
  doxygen Doxyfile
}

check() {
  cd "$srcdir/$pkgbase-$pkgver"

  # Enabled here, not in build(), so --nocheck needs no Catch2
  cmake -B build -DBUILD_TESTING=ON
  cmake --build build
  ctest --test-dir build --output-on-failure --no-tests=error
}

package_libfronius() {
  pkgdesc="Library to access Fronius inverters and meters"
  depends=('libmodbus')
  optdepends=('libfronius-docs: HTML documentation')
  options=('strip' 'debug' 'staticlibs')
  
  cd "$srcdir/$pkgbase-$pkgver"
  cmake --install build --prefix "${pkgdir}/usr"

  # License
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_libfronius-docs() {
  pkgdesc="HTML documentation for ${pkgbase}"
  optdepends=('graphviz: diagrams for docs')
  options=('!strip' '!debug')
  arch=('any')
  
  cd "$srcdir/$pkgbase-$pkgver"

  # Readme
  install -d "$pkgdir/usr/share/doc/$pkgbase"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgbase/README.md"

  # License
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  
  # HTML files
  if [[ -d "docs/html" ]]; then
    cp -a "docs/html" "$pkgdir/usr/share/doc/$pkgbase/"
  else
    echo "Warning: Doxygen HTML documentation not found. Did you run doxygen in build()?"
  fi
}
