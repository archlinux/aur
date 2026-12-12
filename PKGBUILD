# Maintainer: Neowutran <aur at neowutran dot ovh>
pkgname="dane-without-root"
backup=(etc/dane-proxy/dane-proxy.conf)
pkgver='0.1.68'
pkgrel=1
arch=('x86_64' 'i686' 'aarch64' 'armv7h' 'armv6h' 'riscv64')
pkgdesc="Multiple DANE tools that do not use the DNSSEC root key for validation"
url='https://sr.ht/~yukikoo/dane_without_root/'
license=(AGPL-3.0-or-later)
depends=(
  dnssec-without-root
  openssl
  libgcc 
  glibc
)
optdepends=('start-stop-daemon: sysv support')
makedepends=(cargo git curl pkgconf openssl)
sha256sums=('7b90b9871c48668affdbdc60c2cc37cef5e8d7ddf4dfb4fe6da547da5126ae30')
source=("git+https://git.sr.ht/~yukikoo/dane_without_root?signed#tag=dane-${pkgver}")
validpgpkeys=('FB798BFB115895C9C95900649C2B29DD4A62ED27')
backup=(
'etc/dane-proxy/dane-proxy.conf'
)
install='proxy_certificate.install'

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
export AWS_LC_SYS_STATIC=1
export CFLAGS+=' -ffat-lto-objects'

prepare() {
    cd "$srcdir/dane_without_root"
    cargo fetch --locked
    cargo install cargo-c
}
build() {
   cd "$srcdir/dane_without_root"
   cargo build --frozen --release --bin dane-without-root-client --features client,doh,aws_lc_rs --no-default-features
   cargo build --frozen --release --bin dane-without-root-proxy --features proxy,doh,aws_lc_rs --no-default-features
   cargo cinstall --frozen --release --lib --features doh,capi,aws_lc_rs --no-default-features --destdir=./target/release/ --prefix=/usr
   upx --best --no-lzma --brute target/release/dane-without-root-proxy
   upx --best --no-lzma --brute target/release/dane-without-root-client
}
check() {
    cd "$srcdir/dane_without_root"
    ./tests/generate_attack.sh
    DANE_WITHOUT_ROOT_SYSTEM_VALID_DOMAIN_FILE=./implementation/valid_dane_domain.txt \
    DNSSEC_WITHOUT_ROOT_DIRECTORY=./dnssec_keys/usr/share/dnssec-keys/ \
    DANE_WITHOUT_ROOT_IS_REPLAY=1 \
    cargo test --frozen --features capi,wrapper_rustls,wrapper_openssl,client,doh,aws_lc_rs
}
package() {
   cd "$srcdir/dane_without_root/implementation/"
   install -vDm 0644 dane-proxy.service -t             "$pkgdir"/usr/lib/systemd/system
   install -vDm 0644 dane-proxy.sysusers               "$pkgdir"/usr/lib/sysusers.d/dane-proxy.conf
   install -vDm 0644 dane-proxy.tmpfiles               "$pkgdir"/usr/lib/tmpfiles.d/dane-proxy.conf
   install -vDm 0644 dane-without-root-client.1        "$pkgdir"/usr/share/man/man1/dane-without-root-client.1
   install -vDm 0644 dane-without-root-proxy.1         "$pkgdir"/usr/share/man/man1/dane-without-root-proxy.1
   install -vDm 0755 -t "$pkgdir/etc/init.d/"          "dane-proxy"
   install -vDm 0755 -t "$pkgdir/usr/bin/"             "../target/release/$pkgname-proxy"
   install -vDm 0755 -t "$pkgdir/usr/bin/"             "../target/release/$pkgname-client"
   install -vDm 0644 -t "$pkgdir/usr/include/"         ../target/release/usr/include/dane_without_root/dane_without_root.h
   install -vDm 0644 -t "$pkgdir/usr/lib/"             ../target/release/usr/lib/libdane_without_root.so.0.1.68
   install -vDm 0644 -t "$pkgdir/usr/lib/pkgconfig/"   ../target/release/usr/lib/pkgconfig/dane_without_root.pc
   install -vdm 0755 "$pkgdir"/etc/dane-proxy
   install -vDm 0644 dane-proxy.conf                   "$pkgdir"/etc/dane-proxy/dane-proxy.conf
   install -vDm 0644 openssl.cnf                       "$pkgdir"/etc/dane-proxy/openssl.cnf
   install -vDm 0644 valid_dane_domain.txt -t          "$pkgdir"/usr/share/dane-without-root
   ln -sf "libdane_without_root.so.0.1.68"             "$pkgdir/usr/lib/libdane_without_root.so.0.1"
   ln -sf "libdane_without_root.so.0.1.68"             "$pkgdir/usr/lib/libdane_without_root.so"
   touch "$pkgdir/etc/dane-proxy/valid_dane_domain.txt"
   touch "$pkgdir/etc/dane-proxy/known_hosts"
}
