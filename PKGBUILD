# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=hushward-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Microphone noise suppression for PipeWire, powered by NVIDIA RE-USE'
arch=('x86_64')
url='https://github.com/OneNoted/hushward'
license=('MIT' 'Apache-2.0')
depends=('curl' 'glibc' 'libgcc' 'libpulse' 'pipewire-audio' 'pipewire-pulse' 'vulkan-icd-loader')
optdepends=('vulkan-driver: run on the GPU')
provides=('hushward')
conflicts=('hushward')
options=('!debug')
source=("$url/releases/download/v$pkgver/hushward-$pkgver-linux-x86_64.tar.gz")

package() {
  cd "hushward-$pkgver-linux-x86_64"
  install -Dm755 hushward "$pkgdir/usr/bin/hushward"
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" hushward.service
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE licenses/*
}
sha256sums=('5e209d020a13dc9146af72a26c763f585bc728bb27dcbcda14a5bc1a9ed283a0')
