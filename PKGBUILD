# Maintainer: taotieren <admin@taotieren.com>

pkgbase=img2kvm-rs
pkgname=img2kvm-rs
pkgver=0.3.0
pkgrel=1
pkgdesc="A utility that convert disk image in Proxmox VE."
arch=('x86_64')
url="https://github.com/ywjno/img2kvm-rs"
license=('MIT')
provides=(${pkgbase} ${pkgbase%-rs})
conflicts=(${pkbase} ${pkgbase%-rs})
replaces=()
depends=(
    libbz2.so
    libgcc_s.so
    libstdc++.so
    liblzma.so
)
makedepends=(
    'git'
    'cargo'
)
optdepend=('qemu-img: QEMU tooling for manipulating disk images'
    'Proxmox VE: qm')
backup=()
options=('!strip' '!lto' '!debug')
install=${pkgname}.install
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('59aed45776e74334f7519e62338a43912f5842460186b92f075fb9e1376ca7a5')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
    cd "${srcdir}/${pkgname}"
    cargo fetch --locked --target host-tuple
    cargo fetch --target "$CARCH-unknown-linux-gnu"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    cd "${srcdir}/${pkgname}/"
    cargo build --release --all-features
}

check() {
    cd "${srcdir}/${pkgname}/"
    cargo test --release --all-features
}

package() {
    cd "${srcdir}/${pkgname}/"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    cargo install --no-track --all-features --root "$pkgdir/usr/" --path .
    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
