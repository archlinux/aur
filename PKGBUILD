# Maintainer: AsamK <asamk@gmx.de>
pkgname=sequoia-octopus-librnp
pkgver=1.12.0
pkgrel=2
pkgdesc='A Sequoia-based OpenPGP Backend for Thunderbird'
url="https://gitlab.com/sequoia-pgp/${pkgname}"
source=("$pkgname-$pkgver.tar.gz::https://gitlab.com/sequoia-pgp/${pkgname}/-/archive/v$pkgver/${pkgname}-v$pkgver.tar.gz"
        "${pkgname}.hook"
        "add-rnp_key_get_version.patch"
        "rusqlite-0.37.patch"
        "xdg-profile-dir.patch")
arch=('i686' 'x86_64' 'arm' 'armv7h' 'armv6h' 'aarch64')
license=('GPL2')
makedepends=('cargo' 'clang' 'capnproto')
install="${pkgname}.install"
depends=('thunderbird' 'openssl')
# GCC LTO objects from aws-lc-sys can't be linked by rust's default linker (lld)
options=('!lto')
sha256sums=('33d349bc31d9797c157d945abfac67702890f09731fd72702468cbbdfacb5dce'
            'aa2bda370a1e9b4a880e275291caac486db65095c34d013561d6127777589709'
            '9167ed4a3bf163501f44dde8623f1f2cd2c98904e40bea37a14109befec59726'
            'de1d39c13ad96f1c76ba34c969fd064a7c590aabbdfc1788491e900571f9db47'
            '2024df01e9bd10a0d88210df8853eacd6397def2d20f5619a967529a54f11a0c')

prepare () {
  cd "$srcdir/$pkgname-v$pkgver"
#  sed -i 's/^const CLAIMED_RNP_VERSION: \[u32; 3\] = \[.*\];$/const CLAIMED_RNP_VERSION: [u32; 3] = [0, 16, 3];/' src/version.rs
  # Required by Thunderbird >= 157, not yet implemented upstream as of 1.12.0
  patch -Np1 -i "$srcdir/add-rnp_key_get_version.patch"
  # rusqlite >= 0.38 uses functions that Thunderbird's libmozsqlite3.so doesn't export. They then
  # resolve to the system's libsqlite3.so, and mixing both libraries crashes Thunderbird.
  patch -Np1 -i "$srcdir/rusqlite-0.37.patch"
  # Thunderbird >= 154 creates new profiles in $XDG_CONFIG_HOME/thunderbird, not yet supported
  # upstream as of 1.12.0
  patch -Np1 -i "$srcdir/xdg-profile-dir.patch"
  cargo fetch
}

build () {
  cd "$srcdir/$pkgname-v$pkgver"

  cargo build --locked --release --no-default-features --features crypto-openssl --target-dir target
}

# Improve when https://bugzilla.mozilla.org/show_bug.cgi?id=1698540 is done
package() {
  cd "$srcdir/$pkgname-v$pkgver"

  install -Dm755 target/release/libsequoia_octopus_librnp.so "${pkgdir}/usr/lib/libsequoia_octopus_librnp.so"
  install -Dm644 "${srcdir}/${pkgname}.hook" "${pkgdir}/usr/share/libalpm/hooks/${pkgname}.hook"
}
