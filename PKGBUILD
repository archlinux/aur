# Maintainer: Gojkira
# SPDX-License-Identifier: 0BSD
pkgname=swaylock-plugin-elogind
_pkgname=swaylock-plugin
pkgver=1.8.8
pkgrel=1
pkgdesc='A non-systemd version of swaylock-plugin'
license=('MIT')
arch=('i686' 'x86_64' 'arm' 'armv6h' 'armv7h' 'aarch64')
makedepends=('meson' 'ninja' 'scdoc' 'wayland-protocols')
depends=(
  'glibc' 'wayland' 'cairo' 'pam' 'libxkbcommon' 'elogind' 'glib2'
  'gdk-pixbuf2' 'swaybg'
)
optdepends=(
  'mpvpaper: to implement video backgrounds'
  'windowtolayer: to use a terminal as background'
)
backup=(etc/pam.d/swaylock-plugin)
url="https://github.com/mstoeckl/swaylock-plugin"
source=("https://github.com/mstoeckl/swaylock-plugin/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=("e2ab5f0a91300027fb0865730b4467d5cfc83c74028f8fee628326b61a26018e")
build() {
    echo "Configuring build shim for libelogind..."
    mkdir -p "${srcdir}/pkgconfig-shim"

	# Determine the actual path of the .pc file to avoid hardcoding /usr/lib
    local _elogind_pc
    _elogind_pc=$(pkg-config --variable=pcfiledir libelogind)/libelogind.pc

    ln -sf "$_elogind_pc" "${srcdir}/pkgconfig-shim/libsystemd.pc"
    export PKG_CONFIG_PATH="${srcdir}/pkgconfig-shim:$PKG_CONFIG_PATH"

    arch-meson "$_pkgname-$pkgver" build
    meson compile -C build
}
package() {
    meson install -C build --destdir "$pkgdir"
    install -Dm644 "$_pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

