# Maintainer: Nils Pukropp <contact@narl.io>
pkgname=proton-sift-git
pkgver=0.1.2.r0.ge746299
pkgrel=1
pkgdesc="Unofficial app that shows what fills your Proton Drive and cleans it up (git main)"
arch=('x86_64')
url="https://github.com/narrrl/proton-sift"
_repo="https://github.com/narrrl/proton-sift"
license=('MIT')
depends=('dbus' 'polkit' 'fontconfig' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'hicolor-icon-theme' 'xdg-utils' 'ca-certificates'
         'gcc-libs' 'glibc')
makedepends=('cargo' 'pkgconf' 'git')
optdepends=('gnome-keyring: keep the sign-in over the Secret Service API'
            'kwallet: keep the sign-in over the Secret Service API')
provides=("${pkgname%-git}=$pkgver")
conflicts=('proton-sift' 'proton-sift-bin')
options=('!lto')
source=("$pkgname::git+$_repo.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  git describe --long --abbrev=7 --tags 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  # With libcrypto-awslc installed, aws-lc-sys links the system library, whose
  # symbols lack the aws_lc_ prefix rustls calls, and the link fails. Build
  # the bundled copy.
  export AWS_LC_SYS_USE_SYSTEM=0
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p sift-desktop --bin proton-sift
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$pkgname"
  bash packaging/install.sh "$pkgdir" target/release/proton-sift
  if [[ $pkgname != proton-sift ]]; then
    mv "$pkgdir/usr/share/licenses/proton-sift" "$pkgdir/usr/share/licenses/$pkgname"
  fi
}
