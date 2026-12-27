# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=whispers-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Local speech-to-text dictation for Wayland'
arch=('x86_64')
url='https://github.com/OneNoted/whispers'
license=('MIT')
depends=('bzip2' 'curl' 'glibc' 'libgcc' 'pipewire-audio' 'quickshell' 'tar' 'wl-clipboard' 'wtype')
optdepends=('libnotify: show the status without Quickshell')
provides=('whispers')
conflicts=('whispers' 'whispers-cuda-bin' 'whispers-vulkan-bin')
replaces=('whispers-cuda-bin' 'whispers-vulkan-bin')
options=('!debug')
source=("$url/releases/download/v$pkgver/whispers-$pkgver-x86_64-unknown-linux-gnu.tar.gz")

package() {
  cp -r "whispers-$pkgver-x86_64-unknown-linux-gnu" "$pkgdir/usr"
  mv "$pkgdir/usr/share/licenses/"{whispers,$pkgname}
}
sha256sums=('87aee32636af45976c76e3d9d752b294783699cf4123f2b5f697315ef1d958f9')
