# Maintainer: Axel Haustant <noirbizarre@gmail.com>
#
# VCS package: tracks the `main` branch. `pkgver` is derived by makepkg, so this
# PKGBUILD carries no `@VERSION@` placeholder.

pkgname=git-wipe-git
_pkgname=git-wipe
pkgver=0.10.0.r0.ga409c3f
pkgrel=1
pkgdesc="Wipe out merged local branches and worktrees (git)"
arch=('x86_64' 'aarch64')
url="https://github.com/noirbizarre/git-wipe"
license=('MIT')
depends=('gcc-libs' 'glibc' 'git')
makedepends=('cargo' 'git' 'jq')
# makepkg adds `-flto=auto` to CFLAGS, and `ring`'s build script (via the `cc`
# crate) picks it up: its objects become GCC LTO bytecode that rustc's lld
# linker cannot read, so the link fails with "undefined symbol: ring_core_*".
# Rust does its own LTO (see `[profile.release]`), so nothing is lost.
#
# `!debug` for the same reason as git-wipe-bin: the release profile sets
# `strip = true`, so there is no debug data to split out, and makepkg would
# otherwise emit an empty git-wipe-git-debug package.
options=('!lto' '!debug')
provides=("$_pkgname=$pkgver")
# `replaces`/`conflicts` on the pre-rename name so `pacman -Syu` migrates
# anyone still on git-synchronizer-git instead of leaving both installed.
conflicts=("$_pkgname" 'git-synchronizer-git')
replaces=('git-synchronizer-git')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	# Strip an optional v prefix defensively; current project tags are unprefixed.
	git describe --long --tags 2>/dev/null |
		sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
		printf "0.0.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	cd "$_pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$_pkgname"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	# Never let a failed rebuild leave a usable path from an earlier build.
	rm -f .cargo-out-dir
	# Capture messages without a pipeline so compilation failures cannot be masked.
	cargo build --frozen --release --all-features --message-format=json-render-diagnostics \
		> .cargo-build.json || return 1
	local package_id
	package_id=$(cargo pkgid --frozen) || return 1
	# Cargo 1.100 changed its internal layout; its JSON reports OUT_DIR even
	# for cached builds. Match the root package exactly, excluding dependencies.
	jq -ers --arg package_id "$package_id" '
		[.[] | select(.reason == "build-script-executed" and .package_id == $package_id) | .out_dir]
		| if length == 1 and (.[0] | type == "string" and length > 0) then .[0]
		else error("could not identify git-wipe OUT_DIR; inspect .cargo-build.json and rebuild") end
	' .cargo-build.json > .cargo-out-dir || return 1
}

check() {
	cd "$_pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --release --all-features
}

package() {
	cd "$_pkgname"

	install -Dm755 target/release/git-wipe "$pkgdir/usr/bin/git-wipe"

	# Use the build's recorded path rather than depending on Cargo's internal layout.
	local out
	if ! read -r out < .cargo-out-dir || [[ ! -d "$out" ]]; then
		printf '%s\n' 'Missing Cargo OUT_DIR; rerun build() before packaging.' >&2
		return 1
	fi
	local artifact
	for artifact in man/git-wipe.1 completions/git-wipe.bash completions/_git-wipe completions/git-wipe.fish; do
		if [[ ! -f "$out/$artifact" ]]; then
			printf 'Missing generated artifact %s; rebuild git-wipe to regenerate documentation.\n' "$out/$artifact" >&2
			return 1
		fi
	done

	# The man pages are not a nicety: git rewrites `git wipe --help` into
	# `git help wipe`, which runs `man git-wipe` and fails without them.
	install -Dm644 -t "$pkgdir/usr/share/man/man1" "$out"/man/*.1

	install -Dm644 "$out/completions/git-wipe.bash" \
		"$pkgdir/usr/share/bash-completion/completions/git-wipe"
	install -Dm644 "$out/completions/_git-wipe" \
		"$pkgdir/usr/share/zsh/site-functions/_git-wipe"
	install -Dm644 "$out/completions/git-wipe.fish" \
		"$pkgdir/usr/share/fish/vendor_completions.d/git-wipe.fish"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
