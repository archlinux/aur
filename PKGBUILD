# Maintainer: Hajos Attila <linux[dot]alucard[at]gmail[dot]com>

pkgname=sunshine-beta-bin
_pkgname=sunshine-beta-bin
pkgver=2026.1230.190632
_gittag=v$pkgver
pkgrel=1
pkgdesc="A self-hosted game stream host for Moonlight"
url="https://app.lizardbyte.dev"
source=(
  "$_pkgname-$pkgver.pkg.tar.zst"::"https://github.com/SunshineStream/Sunshine/releases/download/$_gittag/sunshine-$pkgver-1-x86_64.pkg.tar.zst"
  "sunshine-capabilities.hook"
  "sunshine-beta-bin.install"
)
arch=('x86_64')
license=('GPL-3.0-only')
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
  'libgcc'
  'libmfx'
  'libnotify'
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
  'openssl'
  'opus'
  'qt6-base'
  'qt6-svg'
  'udev'
  'vulkan-icd-loader'
  'wayland'
  'which'
)
optdepends=(
  'cuda: Nvidia GPU encoding support'
  'libva-mesa-driver: AMD GPU encoding support'
  'xorg-server-xvfb: Virtual X server for headless testing'
)
install=sunshine-beta-bin.install
conflicts=('sunshine' 'sunshine-git' 'sunshine-bin')
replaces=('sunshine-bin')
provides=('sunshine-bin')
sha256sums=('e7b24b1a2a531ec49413bab0244193505847483a4e702d87f528fe4531d12552'
            'f0ec806b7922e48bb7127046cf4b72f907220fb5ad136b72cdb1af3239c3a963'
            '7d135a13d5690569080ab7eb5553580cc6bd115586f6a0d4bb7324a3a22c87d9')

package() {
  if [[ -f "usr/bin/sunshine-v$pkgver" ]]; then
    install -Dm755 "usr/bin/sunshine-v$pkgver" "$pkgdir/usr/bin/sunshine"
  elif [[ -f "usr/bin/sunshine-$pkgver" ]]; then
    install -Dm755 "usr/bin/sunshine-$pkgver" "$pkgdir/usr/bin/sunshine"
  else
    install -Dm755 "usr/bin/sunshine" "$pkgdir/usr/bin/sunshine"
  fi

  cp -a "usr/lib" "$pkgdir/usr"
  cp -a "usr/share" "$pkgdir/usr"

  install -Dm644 "$srcdir/sunshine-capabilities.hook" \
    "$pkgdir/usr/share/libalpm/hooks/sunshine-capabilities.hook"
}
