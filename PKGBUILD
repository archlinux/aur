# Maintainer: chung <me@chungn.com>
# Maintainer: Jay Chu <tothesong at gmail dot com>

pkgname=sunshine-bin
_pkgname=${pkgname%-bin}
pkgver=2026.914.233613
_gittag=v$pkgver
pkgrel=2
pkgdesc="A self-hosted game stream host for Moonlight."
url="https://app.lizardbyte.dev/Sunshine"
source=(
    "$_pkgname-$pkgver-1-x86_64.pkg.tar.zst"::"https://github.com/LizardByte/Sunshine/releases/download/$_gittag/sunshine-$pkgver-1-x86_64.pkg.tar.zst"
)
arch=('x86_64')
license=('GPL-3.0-only')
options=('!strip' '!debug')
install=sunshine.install
depends=(
    'avahi'
    'curl'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libayatana-appindicator'
    'libcap'
    'libdrm'
    'libevdev'
    'libmfx'
    'libpipewire'
    'libpulse'
    'libstdc++'
    'libva'
    'libx11'
    'libxcb'
    'libxfixes'
    'libxrandr'
    'libxtst'
    'mesa'
    'miniupnpc'
    'numactl'
    'openssl-3'
    'opus'
    'qt6-base'
    'qt6-svg'
    'udev'
    'vulkan-icd-loader'
    'wayland'
    'which'
)
optdepends=(
    'xorg-server-xvfb: Virtual X server for headless testing'
)
# makedepends=('patchelf')
conflicts=('sunshine')
provides=("sunshine=$pkgver")
sha256sums=('17eb8c4d823a2693038f40aeeab56943ef0d5d6ace8ac90b3693905b0acbba87')

# prepare() {
#     patchelf \
#     "usr/bin/sunshine"
#     --replace-needed libminiupnpc.so.{18,21} \
#     --replace-needed libicuuc.so.7{5,6} \
#     --replace-needed libboost_locale.so.1.8{3,6}.0 \
#     --replace-needed libboost_log.so.1.8{3,6}.0 \
#     --replace-needed libboost_filesystem.so.1.8{3,6}.0 \
#     --replace-needed libboost_program_options.so.1.8{3,6}.0 \
#     --replace-needed libboost_thread.so.1.8{3,6}.0 \
# }

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
