# Maintainer: sanjayadanushka <sanjayadanushka073 at gmail dot com>
#
# libfprint with ELAN7001 press-mode support, built on the SIGFM fork.
# Does NOT replace the distro libfprint: installs to /opt/elanspi-press and
# points fprintd at it via a systemd drop-in.

pkgname=libfprint-elanspi-press-git
pkgver=r1638.07306bb
pkgrel=1
pkgdesc="libfprint with ELAN7001 SPI fingerprint press-mode support (SIGFM fork)"
arch=('x86_64')
url="https://github.com/sanjayadanushka712/elanspi-press"
license=('LGPL-2.1-or-later')
depends=('fprintd' 'glib2' 'libgudev' 'libgusb' 'opencv' 'gcc-libs')
makedepends=('git' 'meson' 'ninja' 'pkgconf' 'systemd' 'polkit')
install="$pkgname.install"
source=("git+https://github.com/goodix-fp-linux-dev/libfprint.git#commit=07306bbc9256942595e31fb0f407b364ffa24d07"
        "0001-elanspi-press-mode.patch"
        "LICENSE")
sha256sums=('SKIP'
            'f6ebf2ef9138bff9ed48dad1e7f04bb54233a7fe6aa9a3ee7bd8ec084e2e5d89'
            '5df07007198989c622f5d41de8d703e7bef3d0e79d62e24332ee739a452af62a')
options=('!debug')

pkgver() {
  cd "$srcdir/libfprint"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/libfprint"
  patch -Np1 -i "$srcdir/0001-elanspi-press-mode.patch"
}

build() {
  cd "$srcdir/libfprint"
  meson setup --wipe build \
    --buildtype=release \
    -Ddrivers=elanspi \
    -Dudev_rules=disabled \
    -Dudev_hwdb=disabled \
    -Ddoc=false \
    -Dintrospection=false
  ninja -C build
}

package() {
  install -d "$pkgdir/opt/elanspi-press/lib"
  install -m 0755 "$srcdir/libfprint/build/libfprint/libfprint-2.so.2.0.0" \
    "$pkgdir/opt/elanspi-press/lib/"
  ln -sfn libfprint-2.so.2.0.0 "$pkgdir/opt/elanspi-press/lib/libfprint-2.so.2"
  ln -sfn libfprint-2.so.2 "$pkgdir/opt/elanspi-press/lib/libfprint-2.so"

  install -d "$pkgdir/usr/lib/systemd/system/fprintd.service.d"
  cat > "$pkgdir/usr/lib/systemd/system/fprintd.service.d/90-elanspi-press.conf" <<'EOF'
[Service]
Environment="LD_LIBRARY_PATH=/opt/elanspi-press/lib"
EOF

  install -Dm 0644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
