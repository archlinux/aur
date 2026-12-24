# Maintainer: Nils Pukropp <contact@narl.io>
pkgname=proton-sift
pkgver=0.1.1
pkgrel=1
pkgdesc="Unofficial app that shows what fills your Proton Drive and cleans it up"
arch=('x86_64')
url="https://github.com/narrrl/proton-sift"
_repo="https://github.com/narrrl/proton-sift"
license=('MIT')
depends=('dbus' 'polkit' 'fontconfig' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'hicolor-icon-theme' 'xdg-utils' 'ca-certificates'
         'gcc-libs' 'glibc')
makedepends=('cargo' 'pkgconf')
optdepends=('gnome-keyring: keep the sign-in over the Secret Service API'
            'kwallet: keep the sign-in over the Secret Service API')
conflicts=('proton-sift-bin' 'proton-sift-git')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$_repo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a092a13c3388fed74eb5bd98ff37fe7e061b8c9cd4b85b119f79bdf736e7433b')
_srcname="proton-sift-$pkgver"

prepare() {
  cd "$_srcname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_srcname"
  # With libcrypto-awslc installed, aws-lc-sys links the system library, whose
  # symbols lack the aws_lc_ prefix rustls calls, and the link fails. Build
  # the bundled copy.
  export AWS_LC_SYS_USE_SYSTEM=0
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p sift-desktop --bin proton-sift
}

check() {
  cd "$_srcname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$_srcname"
  bash packaging/install.sh "$pkgdir" target/release/proton-sift
  if [[ $pkgname != proton-sift ]]; then
    mv "$pkgdir/usr/share/licenses/proton-sift" "$pkgdir/usr/share/licenses/$pkgname"
  fi
}
