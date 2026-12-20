# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.7.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with terminal and desktop interfaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig'
         'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb' 'libx11'
         'vulkan-icd-loader' 'vulkan-driver')
provides=("mcbtodo=$pkgver")
conflicts=('mcbtodo')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-suite-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-suite-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-suite-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-suite-linux-aarch64.tar.gz")
sha256sums_x86_64=('ac7621247c8c42fa4db6d824a712b4490ef32ae68bdaa7b141e5e57182ad7c94')
sha256sums_aarch64=('2a4d8f46ea82f16c15e845fdf60e31e0693df3b66ac03a1fc87b56cc309fdbd8')

check() {
  cd "$srcdir/mcbtodo-suite-linux-$CARCH/usr/bin"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]]
  ./mcbtodo serve --help >/dev/null
}

package() {
  cd "$srcdir/mcbtodo-suite-linux-$CARCH"
  local program file
  for program in mcbtodo mcbtodo-desktop; do
    install -Dm755 "usr/bin/$program" "$pkgdir/usr/bin/$program"
  done
  for file in usr/share/applications/mcbtodo.desktop usr/lib/systemd/user/mcbtodo-daemon.service \
              usr/share/doc/mcbtodo/version \
              usr/share/licenses/mcbtodo/{LICENSE,third-party-notices.md}; do
    install -Dm644 "$file" "$pkgdir/$file"
  done
}
