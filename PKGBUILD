# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb-desktop
pkgver=0.10.0
pkgrel=1
pkgdesc='Native desktop for mcb workspaces, documents and plugins'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb-desktop'
license=('Apache-2.0')
depends=('mcb=0.9.0' 'glibc' 'libgcc' 'fontconfig' 'freetype2' 'noto-fonts-cjk'
         'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd')
makedepends=('cargo')
checkdepends=('desktop-file-utils')
optdepends=('mcb-todo: task workspaces and planning'
            'mcb-mail: mail workspaces'
            'typst: render document pages'
            'systemd: manage the supervisor as a user service'
            'xdg-desktop-portal: open approved links in external applications'
            'vulkan-icd-loader: Vulkan rendering with a compatible driver'
            'vulkan-driver: GPU driver for Vulkan rendering')
options=('!lto')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-core-source.tar.gz"
        'mcb-desktop.desktop')
sha256sums=('ec4ba3a3821b3ed20d8d769702ddc0ede5ba2c82722bfecb39bf38470edc8e39' '230450659182b99c496ade84948032c4c5e41c0bb74bff69988a6087506d52b2')

build() {
  cd "$srcdir/$pkgname"
  unset CARGO_BUILD_TARGET
  export CARGO_TARGET_DIR="$PWD/target"
  cargo xtask build --release
}

check() {
  cd "$srcdir/$pkgname/target/release"
  local version
  version=$(./mcb-desktop --version)
  [[ $version == "mcb-desktop $pkgver" ]]
  desktop-file-validate "$srcdir/mcb-desktop.desktop"
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$srcdir/mcb-desktop.desktop" "$pkgdir/usr/share/applications/mcb-desktop.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
