# Maintainer: Velocifyer <velocifyer [at  velocifyer.com

pkgname=sequoia-git
pkgver=0.6.1
pkgrel=2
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
	"sequoia-git-$pkgver::git+https://gitlab.com/sequoia-pgp/sequoia-git.git#tag=v$pkgver?signed"
	'switch-backend-to-openssl.patch'
)
b2sums=('eaac1827f8fa4a0b12d03a371e64cbca764a0260ebabd030d28b54cdbdaef9009cd279c0e1b8a972fe8808a9e1b376cf6f801fc4aea7acfb33e983a68a53d8de'
        'SKIP')
validpgpkeys=(
    'CBCD8F030588653EEDD7E2659B7DD433F254904A' # Justus Winter <justus@sequoia-pgp.org>
	'D2F2C5D45BE9FDE6A4EE0AAF31855247603831FD' # Justus Winter <justus@sequoia-pgp.org>
	'F7173B3C7C685CD9ECC4191B74E445BA0E15C957' # Neal H. Walfield <neal@pep.foundation>
	'8F17777118A33DDA9BA48E62AACB3243630052D9' # Neal H. Walfield <neal@pep.foundation>
)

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
