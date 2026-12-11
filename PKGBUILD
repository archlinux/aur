# Maintainer: manner82

pkgbase=artitux
pkgname=('artitux' 'artitux-kmod-dkms')
pkgver=1.1.5
pkgrel=2
pkgdesc="Lightweight Rust compatibility runtime for Windows games running through Wine and Proton"
arch=('x86_64')
url="https://github.com/Lumice/artitux"
license=('AGPL-3.0-or-later')
depends=('glibc' 'sh')
makedepends=('cargo' 'gcc' 'binutils' 'dkms')
source=(
  "$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "artitux"
)

sha256sums=('9e26c96f636c6488a170201a1f6a8cc6c1f8ccfb4bdb38b315b94951d54aefab'
            'd691454f95ca7d391f6686d74e3f95911d4edbe783e799adea52b72698b90947')

prepare() {
  cd "$pkgbase-$pkgver"
  # Avoid rustup attempting to download IDE/doc components
  rm -f rust-toolchain.toml
  # Track DKMS sources by release, even when upstream's module version is unchanged.
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"$pkgver\"/" kmod/dkms.conf
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_NET_OFFLINE=true
  cargo xtask build --output target/runtime/Artitux.so
}

check() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_NET_OFFLINE=true
  cargo test --frozen --workspace
  bash tests/launcher.sh target/runtime/Artitux.so
  sh -n "$srcdir/artitux"
}

package_artitux() {
  optdepends=(
    'wine: running Windows games with Wine'
    'gamescope: micro-compositor session support'
    'artitux-kmod-dkms: per-process UMIP handling and VBS 2.0 XCR0 support'
    'cpuid-fault-emulation-dkms: CPUID fault emulation on AMD Zen 1-3 processors'
    'zenity: graphical error notification dialogs'
  )
  conflicts=('linuwux-runtime-git' 'linuwux-runtime')

  cd "$pkgbase-$pkgver"
  install -Dm755 target/runtime/Artitux.so "$pkgdir/usr/lib/Artitux.so"
  install -Dm755 "$srcdir/artitux" "$pkgdir/usr/bin/artitux"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname/docs"
  install -Dm644 kmod/README.md "$pkgdir/usr/share/doc/$pkgname/kmod/README.md"
}

package_artitux-kmod-dkms() {
  pkgdesc="Per-process UMIP and XCR0 kernel module for Artitux (DKMS)"
  license=('GPL-2.0-only')
  depends=('dkms')
  optdepends=(
    'linux-headers: build for the stock kernel'
    'linux-lts-headers: build for the LTS kernel'
    'linux-zen-headers: build for the Zen kernel'
    'linux-hardened-headers: build for the hardened kernel'
  )

  cd "$pkgbase-$pkgver"
  install -Dm644 kmod/{Makefile,main.c,artitux_kmod.h,dkms.conf} \
    -t "$pkgdir/usr/src/artitux-kmod-$pkgver"
  install -Dm644 kmod/modules-load.d/artitux.conf \
    "$pkgdir/usr/lib/modules-load.d/artitux.conf"
  install -Dm644 kmod/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
