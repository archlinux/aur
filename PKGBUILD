# Maintainer: Quinn Heath <qheath@bu.edu>
# Most recent update Jan. 1, 2027.
#
# USE AT YOUR OWN RISK. NO GUARANTEES OR WARRANTIES PROVIDED BY PKGBUILD AUTHOR
# OR ANY FUTURE PACKAGE MAINTAINER. PKGBUILD AUTHOR UNAFFILIATED WITH UPSTREAM.
#
# Binaries of release versions are available at https://degenview.app 
#
# WARNING: This package can be granted access to your real life financial 
# trading and brokerage accounts.  If you intend to connect real-life accounts 
# to this application consider using a version approved for release by the
# project. It is dangerous to connect real bank accounts to this package that 
# runs potentially unreviewed or unauthorized code from the internet.
# 
# WARNING: This PKGBUILD builds and tracks the project's git and will build the
# most recent commit available from Github at any given time. The only checks in 
# the check() function run by default contains the project's own recommended 
# post-build tests which could be changed by a rogue upstream commit.
#
# NOTE: 2027-01-01: The check() function fails but the package builds in a chroot 
# successfully with the makepkg --nocheck flag and base-devel packages. The test
# failing is a reported issue with a pending bug fix.
#
# NOTE: The commit history of this project suggests heavy reliance on 
# LLM/AI-driven development.

pkgname=degenview-git
# Per VCS submission guidelines, pkgver below is only updated when an update to 
# the PKGBUILD is otherwise needed. You should only report out-of-date if your
# package manager fails to actually report new versions.
pkgver=v0.6.0.rc.64.r1.g9bd9a89
pkgrel=1
pkgdesc="TradingView alternative with Pine Script & MT5 support (developer build)"
arch=('x86_64')
url="https://github.com/degenview/degenview"
license=('AGPL-3.0-or-later')
groups=()
depends=()
makedepends=('cargo' 'zstd' 'sqlite' 'git' 'jq')
source=('degenview::git+https://github.com/degenview/degenview.git')
provides=('degenview=${pkgver}')
conflicts=('degenview')
replaces=()
backup=()
# !strip results in a makepkg warning but without the changes to build flags the 
# build fails.
options=('!lto' '!strip')
install=
noextract=()
sha256sums=('SKIP')

pkgver() {
  cd "degenview"
  git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "degenview"
	# As the project builds without nightly features, the stable toolchain is
	# # currently used.
	export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
	cd "degenview"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	# The build will fail without unbundling these packages.
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	cargo build --frozen --release --all-features
}

check() {
	cd "degenview"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	cargo test --frozen --workspace
	cargo test --features corpus
}

package() {
	# The developers provide several alternate icons, this package sets one.
	install -Dm0644 degenview/assets/brand/DegenView-512-rounded.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/degenview.png"
	install -Dm0644 degenview/packaging/degenview.desktop "${pkgdir}/usr/share/applications/degenview.desktop"
	cd "degenview/target/release"
	install -Dm0755 degenview -t "${pkgdir}/usr/bin/"
}
