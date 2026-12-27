# Maintainer: auerd
# Independent Arch Linux packaging of the Goodix USB 27c6:5125 libfprint driver
# from https://github.com/sorguido/goodix-27c6-5125 (upstream targets Fedora KDE only).

pkgname=libfprint-goodix-5125
_upstream_commit=4bc1f308071768b4f8045e58b4d12937bfa8ada2
pkgver=1.94.100.r4bc1f30
pkgrel=2
pkgdesc="libfprint with the Goodix USB 27c6:5125 driver (Huawei MateBook / Honor MagicBook, firmware APP12508/APP12509)"
arch=(x86_64)
url="https://github.com/sorguido/goodix-27c6-5125"
license=('LGPL-2.1-or-later' 'GPL-2.0-or-later')
depends=(glib2 glibc libgcc libgudev libgusb openssl pixman)
makedepends=(gcc git meson ninja pkgconf python)
optdepends=('fprintd: fingerprint enrollment and PAM authentication')
provides=("libfprint=1.94.100" "libfprint-2.so=2-64")
conflicts=(libfprint)
install=libfprint-goodix-5125.install
options=(!lto !debug)
source=(
  "goodix-27c6-5125::git+https://github.com/sorguido/goodix-27c6-5125.git#commit=${_upstream_commit}"
  "pr-62-enrollment-lifecycle.patch"
  "pr-61-fresh-preprocessor.patch"
  "goodix-5125-release-recovery.patch"
  "99-goodix-fprint-reset"
  "kde-pam"
)
sha256sums=(
  SKIP
  d678d785e598afdffdc81c796ca3a8f06a64a6de2490c70b233851b255118861
  0e57ed9a463b70abc274849957f4c4a01b395ce7eb16416b670adee944f78898
  a0518b77d41ec321507c74aad1bdd9ee498140503c0001efeaf64eb87d46fca3
  d33435f177b3ac317fc06676f2dd5c40e8a2de8702f41f0b415146e8e8a9d401
  14cc5fe2425f38546854a09b13809bbae6eff197107612f52e5cabae305bcf96
)

_native() {
  # Same steps as upstream production/build-chicago-native.py (pinned, self-contained sources).
  local native_src="$srcdir/goodix-27c6-5125/production/chicago-native"
  local out="$srcdir/native"
  rm -rf "$out" && mkdir -p "$out"
  local i=0 f
  for f in $(ls "$native_src"/chicago/*.c | sort) $(ls "$native_src"/common/*.c | sort); do
    cc -std=c11 -O2 -g -fPIC -w -I "$native_src/chicago" -I "$native_src/common" \
       $(pkg-config --cflags gio-2.0) -c "$f" -o "$(printf '%s/%02d.o' "$out" "$i")"
    i=$((i + 1))
  done
  ar rcsD "$out/libgoodix-chicago-native.a" "$out"/*.o
}

prepare() {
  cd "$srcdir/goodix-27c6-5125"
  local p
  for p in pr-62-enrollment-lifecycle.patch \
           pr-61-fresh-preprocessor.patch \
           goodix-5125-release-recovery.patch; do
    git apply --check "$srcdir/$p"
    git apply "$srcdir/$p"
  done
}

build() {
  _native
  # Same meson options as upstream production/build-public.py, minus its Fedora-only checks.
  arch-meson "$srcdir/goodix-27c6-5125/reference/libfprint-fedora44-1.94.100/source" build \
    -Ddrivers=goodix_27c6_5125 \
    -Dintrospection=false -Ddoc=false -Dinstalled-tests=false \
    -Dudev_rules=disabled -Dudev_hwdb=disabled -Dgtk-examples=false \
    -Dgoodix_chicago=true -Dgoodix_production_minimal=true \
    -Dgoodix_chicago_native_archive="$srcdir/native/libgoodix-chicago-native.a" \
    -Dgoodix_chicago_native_include="$srcdir/goodix-27c6-5125/production/chicago-native/chicago"
  meson compile -C build
}

check() {
  # Upstream's offline, hardware-free regression suites (normal + ASan/UBSan builds).
  local t
  for t in "$srcdir"/goodix-27c6-5125/libfprint-driver/tests/run_goodix_*_test.sh; do
    echo "==> $(basename "$t" .sh)"
    sh "$t"
  done
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$srcdir/goodix-27c6-5125/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.upstream"
  install -Dm755 "$srcdir/99-goodix-fprint-reset" "$pkgdir/usr/lib/systemd/system-sleep/99-goodix-fprint-reset"
  install -Dm644 "$srcdir/kde-pam" "$pkgdir/usr/share/libfprint-goodix-5125/kde-pam"
}
