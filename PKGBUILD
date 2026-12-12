# Maintainer: Velocifyer <velocifyer [at  velocifyer.com

pkgname=sequoia-git
pkgver=0.6.1
pkgrel=1
pkgdesc='Authenticate git commit histories with OpenPGP'
url='https://sequoia-pgp.gitlab.io/sequoia-git/'
license=('LGPL-2.0-or-later')
makedepends=(
	'cargo'
)
depends=(
	'glibc'
	'libgcc'
	'openssl'
	'sqlite'
	'libgit2'
)
arch=('x86_64') # Other instruction sets might work
source=(
	"sequoia-git-$pkgver.tar.gz::https://static.crates.io/crates/sequoia-git/sequoia-git-$pkgver.crate"
	'switch-backend-to-openssl.patch'
)
b2sums=('d32120da6800e1f45475cbe3ee3a90b319fc407ef89d2bc4db09b6194687e87e6548a801251f607808b2a61bd51479af1d937b28bdd22e6b57e469feef3dbcf2'
        '35633fc38b497601613ebf2175b2e94febc859269bc8b7950d9675fdd45a6a3838c400afeaee601e98331348129f97bf96c5c7fce8f1c6fa184c541772ed34ea')

prepare() {
	cd "sequoia-git-$pkgver"
	patch -Np1 -i "../switch-backend-to-openssl.patch"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target host-tuple
}

build() {
	export AWS_LC_SYS_USE_SYSTEM=0
	cd "sequoia-git-$pkgver"
	export ASSET_OUT_DIR="$PWD/assets"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
	cargo build --release --frozen
}

package() {
	cd "sequoia-git-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/sq-git"
    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/sequoia-git/LICENSE"
	install -Dm644 assets/shell-completions/sq-git.bash "$pkgdir/usr/share/bash-completion/completions/sq-git"
    install -Dm644 assets/shell-completions/sq-git.fish "$pkgdir/usr/share/fish/vendor_completions.d/sq-git.fish"
    install -Dm644 assets/shell-completions/_sq-git "$pkgdir/usr/share/zsh/site-functions/_sq-git"
    install -Dm644 -t "$pkgdir/usr/share/man/man1/" assets/man-pages/*.1
}
