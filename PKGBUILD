# Maintainer: Axel Haustant <noirbizarre@gmail.com>
#
# Source package. `0.10.0` and `99563471af82b524d9611449722208c41e8de285ca426c719c58797a914a8965` are substituted by
# .github/workflows/aur.yaml from the published release assets.

pkgname=git-wipe
pkgver=0.10.0
pkgrel=1
pkgdesc="Wipe out merged local branches and worktrees"
arch=('x86_64' 'aarch64')
url="https://github.com/noirbizarre/git-wipe"
license=('MIT')
# `git` is a runtime dependency, not just a build one: every operation shells
# out to it, and the test suite builds real repositories with it.
depends=('gcc-libs' 'glibc' 'git')
makedepends=('cargo' 'jq')
# makepkg adds `-flto=auto` to CFLAGS, and `ring`'s build script (via the `cc`
# crate) picks it up: its objects become GCC LTO bytecode that rustc's lld
# linker cannot read, so the link fails with "undefined symbol: ring_core_*".
# Rust does its own LTO (see `[profile.release]`), so nothing is lost.
#
# `!debug` for the same reason as git-wipe-bin: the release profile sets
# `strip = true`, so there is no debug data to split out, and makepkg would
# otherwise emit an empty git-wipe-debug package.
options=('!lto' '!debug')
# `replaces`/`conflicts` on the pre-rename name so `pacman -Syu` migrates
# anyone still on git-synchronizer instead of leaving both installed.
provides=('git-synchronizer')
conflicts=('git-synchronizer')
replaces=('git-synchronizer')
# The project tags without a `v` prefix, so the tag in the URL is `$pkgver`.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('99563471af82b524d9611449722208c41e8de285ca426c719c58797a914a8965')

prepare() {
	cd "$pkgname-$pkgver"
	# Arch's Rust package guidelines: vendor the dependency graph up front so
	# build() can run offline with `--frozen`.
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	# Never let a failed rebuild leave a usable path from an earlier build.
	rm -f .cargo-out-dir
	# `--frozen` honours the tracked Cargo.lock shipped in the tarball, so the
	# package is built from the exact dependency graph upstream CI tested.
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
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --release --all-features
}

package() {
	cd "$pkgname-$pkgver"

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
