# Maintainer: Remik1r3n <remik1r3n@outlook.com>
# Based on Arch Linux official libinput 1.32.0-2 PKGBUILD

pkgbase=libinput-crgestured-git
pkgname=(libinput-crgestured-git libinput-crgestured-tools-git)
pkgver=1.32.0.r2.139e4bf
pkgrel=1
pkgdesc="Input device management and event handling library (with libinput-crgestured touchpad patches)"
url="https://github.com/Remik1r3n/libinput-crgestured"
arch=(x86_64)
license=(MIT)
depends=(
  glibc
  libevdev
  libgcc
  libwacom
  lua
  mtdev
  systemd-libs
)
makedepends=(
  cairo
  git
  glib2
  gtk4
  libx11
  meson
  python
  python-libevdev
  python-pyudev
  python-yaml
  wayland
)
provides=("libinput=$pkgver" "libinput.so=10-64" "libinput-tools=$pkgver")
conflicts=(libinput libinput-tools)
source=(
  "git+https://github.com/Remik1r3n/libinput-crgestured.git"
  "git+https://gitlab.freedesktop.org/libinput/libinput.git#tag=1.32.0"
)
b2sums=(
  'SKIP'
  '0282e8b3c5b1cd1ac68c0b5d9dba67f60c69e747d28bef5eb911e60687238b0beb7ceb2dac6cad80ad511f8eb8ee461cc58964cbbd529c57b28872ed7666dd71'
)

# Set CRGESTURED_SCOPE=universal to exclude the hardware-gated Chromebook and Jinlon patches.

pkgver() {
  cd libinput-crgestured
  printf '1.32.0.r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd libinput

  local _scope="${CRGESTURED_SCOPE:-all}"
  local _patch_root="$srcdir/libinput-crgestured/patches"
  local _patches=(
    "$_patch_root/universal/0001-touchpad-cros-gestures-and-palm.patch"
  )

  if [[ "$_scope" == "all" ]]; then
    _patches+=(
      "$_patch_root/chromebook/0002-chromebook-disable-top-edge-palm.patch"
      "$_patch_root/devices/jinlon/0003-quirks-hp-chromebook-jinlon.patch"
    )
  elif [[ "$_scope" != "universal" ]]; then
    echo "Unsupported CRGESTURED_SCOPE='$_scope' (expected 'all' or 'universal')" >&2
    return 1
  fi

  local _p
  for _p in "${_patches[@]}"; do
    echo "Applying $(basename "$_p")..."
    patch -Np1 -i "$_p"
  done
}

build() {
  local meson_options=(
    -D documentation=false
    -D tests=false
  )

  arch-meson libinput build "${meson_options[@]}"
  meson compile -C build
}

_pick() {
  local p="$1" f d; shift
  for f; do
    d="$srcdir/$p/${f#$pkgdir/}"
    mkdir -p "$(dirname "$d")"
    mv "$f" "$d"
    rmdir -p --ignore-fail-on-non-empty "$(dirname "$f")"
  done
}

check() {
  local _repo="$srcdir/libinput-crgestured"

  make -C "$_repo/tests/replay" clean
  LIBINPUT_LIBDIR="$PWD/build" \
    LIBINPUT_QUIRKS_DIR="$srcdir/libinput/quirks" \
    make -C "$_repo/tests/replay" test
}

package_libinput-crgestured-git() {
  provides=("libinput=$pkgver" "libinput.so=10-64")
  conflicts=(libinput)
  install -Dm644 libinput-crgestured/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"

  meson install -C build --destdir "$pkgdir"

  (
    cd "$pkgdir"

    _pick tools usr/bin
    _pick tools usr/lib/libinput
    _pick tools usr/share/man
    _pick tools usr/share/zsh
  )
}

package_libinput-crgestured-tools-git() {
  pkgdesc+=" (debug utilities)"
  depends=(
    cairo
    glib2
    glibc
    gtk4
    libevdev
    libgcc
    libinput-crgestured-git
    libx11
    python
    python-libevdev
    python-pyudev
    python-yaml
    systemd-libs
    wayland
  )
  provides=("libinput-tools=$pkgver")
  conflicts=(libinput-tools)
  install -Dm644 libinput-crgestured/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"

  cp -a tools/. "$pkgdir/"
}
