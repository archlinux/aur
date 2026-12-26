# Maintainer: Mark Collins

pkgname=vykar-server
_name=vykar
pkgver=0.31.0
pkgrel=2
pkgdesc='Fast, encrypted, deduplicated backups in Rust (optional server component)'
url='https://github.com/borgbase/vykar'
license=('GPL-3.0-or-later')
makedepends=('cargo' 'cairo' 'pango' 'atk')
depends=('glibc' 'libgcc')
arch=('i686' 'x86_64' 'armv6h' 'armv7h')
source=(
  "${_name}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
  "${pkgname}.service"
)
b2sums=('2ac5a227c8f54cfad0541ce7a0ef4aceb9cdb490e5a989ad1aea8d73a4092afa391b4f3ab25e8d7ecc40e9b7cd04375e5268a1a20b30fc935371cf405e7ffb78'
        'c845069ca1acfa1ff753fd53d110eb20ac426eeef15e0e87b46d9c842d75dfde1918ba6a1e80d0a8fb55a7c97eaf9f187ab4a1055ddefc1b43439dcc0aa3e6c1')
	
options=(!lto)

prepare() {
    cd "${_name}-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "${_name}-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # https://github.com/aws/aws-lc-rs/issues/1008#issuecomment-3774105038
    export AWS_LC_SYS_NO_JITTER_ENTROPY=1
    cargo build --frozen --release --package vykar-server
}

check() {
    cd "${_name}-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --package vykar-server
}

package() {
    install -Dm0755 -t "${pkgdir}/usr/bin/" "${_name}-${pkgver}/target/release/$pkgname"
    install -Dm0644 -t "${pkgdir}/usr/lib/systemd/system/" "${pkgname}.service"
}


