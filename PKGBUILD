# Maintainer: リェンーゆく <teamworks1732@gmail.com>

pkgname=libfprint-ft9201
pkgver=1.94.4_20250219
pkgrel=3
pkgdesc="Proprietary driver for FocalTech FT9201, FT9349 and HOLTEK fingerprint readers"
arch=('x86_64')
url="https://github.com/ryenyuku/libfprint-ft9201"
license=('unknown')
groups=('fprint')
depends=('libgcc' 'glib2' 'glibc' 'libgudev' 'libgusb' 'openssl' 'pixman')
makedepends=('tar' 'patchelf')
provides=('libfprint-2.so' 'libfprint=1.94.4')
conflicts=('libfprint')
latest_deb=libfprint-2-2_1.94.4+tod1-0ubuntu1.22.04.2_amd64_20250219.deb
source=("$latest_deb::https://github.com/ryenyuku/libfprint-ft9201/releases/download/1.94.4_20250219/libfprint-2-2_1.94.4+tod1-0ubuntu1.22.04.2_amd64_20250219.deb"
        "shim.c"
        "shim.map")
sha256sums=('fe8c5ebb685718075e1fc04f10378c001e149b80c283d2891318a50e0588401a'
            'bb5f563d5430b9f55ed8552a19353c00337821e4e1d83d2c544c16012f3ee5bc'
            '3251c94e21e59729d1585838a1e537e9e8586ac885dcbeb5a5880238205d0c3b')

prepare() {
  # Extract the debian package
  ar x "$latest_deb"

  # Extract data archive
  tar -xf data.tar.*

  # Add the custom shim
  patchelf --add-needed focaltech-shim.so usr/lib/x86_64-linux-gnu/libfprint-2.so.2.0.0

  # Update udev rules for Arch (replace plugdev with uaccess)
  sed -i 's/GROUP="plugdev"/TAG+="uaccess"/' lib/udev/rules.d/60-libfprint-2.rules
}

build() {
  gcc -shared -fPIC -Wl,--version-script=shim.map -o focaltech-shim.so shim.c $(pkg-config --cflags --libs glib-2.0) -ldl
}

package() {
  # Install library file
  install -Dm755 "usr/lib/x86_64-linux-gnu/libfprint-2.so.2.0.0" \
		"${pkgdir}/usr/lib/libfprint-2.so.2.0.0"

  # Install custom shim file
  install -Dm755 "focaltech-shim.so" \
                "${pkgdir}/usr/lib/focaltech-shim.so"

  # Install udev rules
  install -Dm644 "lib/udev/rules.d/60-libfprint-2.rules" \
		"${pkgdir}/usr/lib/udev/rules.d/60-libfprint-2.rules"

  # Create symlink
  ln -s libfprint-2.so.2.0.0 "${pkgdir}/usr/lib/libfprint-2.so.2"
  ln -s libfprint-2.so.2.0.0 "${pkgdir}/usr/lib/libfprint-2.so"
}
