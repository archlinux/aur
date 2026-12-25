# Maintainer: Hunter Grey <71165939+HunterGrey-cyber@users.noreply.github.com>
#
# eitri-git -- built from source: the public Eitri repo, its neovide fork submodule and the
# public Verdandi repo (for the sidecar's source), plus Node for the Node SEA build. See
# packaging/aur/eitri-bin/PKGBUILD's own header for the licence note this package repeats below.

pkgname=eitri-git
pkgver=0.4.2.0.gc11c93c
pkgrel=1
install=eitri-git.install
pkgdesc="Eitri is a native Linux GUI for your own Neovim, with coding agents, rendered Markdown and tmux-style tiling (built from source)"
arch=('x86_64')
url="https://eitri.cc"
license=('MIT' 'Apache-2.0' 'LGPL-3.0-only' 'MPL-2.0' 'LicenseRef-Anthropic-Claude-Agent-SDK')
depends=('gtk4' 'webkitgtk-6.0' 'glibc' 'gcc-libs')
# !strip: see packaging/aur/eitri-bin/PKGBUILD's own comment -- the same sidecar build (a Node
# SEA executable, from the same packaging/install.sh --build-sidecar-into recipe) is produced here
# too, and makepkg's default strip pass corrupts it. Measured on eitri-bin's build in
# packaging/aur/test-in-container.sh, where the stripped sidecar failed with "Exec format error";
# this package inherits the option rather than having been measured without it.
# !lto: makepkg's default lto option adds -flto=auto to CFLAGS, so the cc crate compiles the
# vendored Lua (mlua's `vendored` feature, lua-src) into GCC LTO bytecode objects -- and rustc links
# x86_64-unknown-linux-gnu through lld, which cannot read GCC's LTO sections. Measured in
# packaging/aur/test-in-container.sh: with lto on, liblua5.4.a's objects carry only .gnu.lto_*
# sections and linking `shell` fails with "ld.lld: error: undefined symbol: lua_gettop" (and every
# other lua_* the mlua crate calls). Rust's own code is unaffected; this only turns off makepkg's
# C-side LTO flags.
# !debug: makepkg's default debug option adds `-C debuginfo=2` to RUSTFLAGS, so every crate is compiled
# with full debug information that cargo's release profile then strips from the binaries again: the
# compile takes about half as long again and the target directory twice the space, for the same package.
options=('!strip' '!lto' '!debug')
optdepends=(
	'neovim: the editor (any nvim >= 0.11 on PATH)'
	'claude-code: the Claude Code CLI the panel drives'
	'noto-fonts: the ⏵⏵ mode glyph'
	'noto-fonts-cjk: Chinese, Japanese and Korean text'
	'neovide: eitri split'
)
# Arch's Rust package guideline (fetch the crate registry in prepare(), build --frozen in
# build()); clang/pkgconf for skia-bindings/gtk4-rs's build scripts; protobuf for
# claude-runtime-protocol's build.rs (CLAUDE.md: "a system protoc ... is a hard build-time
# prerequisite for agent"); nodejs/npm build web/agent-ui (crates/shell/build.rs) and the sidecar
# (apps/claude-sidecar), so build() still reaches the npm registry (an AUR norm this bends). curl fetches
# the pinned Skia archive in prepare(): pacman itself depends on curl, so every makepkg host already
# has it, but the one download tool prepare() calls by name is listed, as eitri-bin lists it.
makedepends=('git' 'cargo' 'clang' 'pkgconf' 'protobuf' 'nodejs' 'npm' 'curl')
provides=('eitri')
conflicts=('eitri')
# _branch: the public branch this package builds. It is main, except on the AUR while main lacks repairs that a patch
# release already has: then it is that release's branch, release/0.4. It goes back to main when main has a
# 0.5 tag, not before: pkgver() counts from the last tag, and main's would be the lower one.
_branch=release/0.4
source=(
	"${pkgname}::git+https://github.com/HunterGrey-cyber/eitri.git#branch=${_branch}"
	"neovide::git+https://github.com/HunterGrey-cyber/neovide.git#branch=neovibe-integration"
	"verdandi::git+https://github.com/HunterGrey-cyber/verdandi.git"
	"node-v22.23.2-linux-x64.tar.xz::https://nodejs.org/dist/v22.23.2/node-v22.23.2-linux-x64.tar.xz"
)
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'd60acfe00a2932254bb0ad20e01b0d74397a0875595de719654b214f4b03f307')

# pkgver(): git describe --long --tags, ARM-safe against a prerelease tag such as v0.2.0-rc.1
# The naive "insert .r before the
# first hyphen" sed breaks on exactly that tag -- `v0.2.0-rc.1-0-g1234567`
# becomes `0.2.0.rrc.1.0-g1234567` (a double "r" from misplacing .r, and an un-substituted trailing
# hyphen makepkg's own pkgver linter rejects outright: "pkgver is not allowed to contain colons,
# forward slashes, hyphens or whitespace"), which is exactly the tag this repo carries for the
# whole 0.2.0-rc.N window. A global substitution has no such blind spot and needs no case split:
#   v0.2.0-rc.1-0-g1234567 -> 0.2.0.rc.1.0.g1234567   (verified against makepkg's check_pkgver)
#   v0.2.0-0-g1234567      -> 0.2.0.0.g1234567         (verified against makepkg's check_pkgver)
pkgver() {
	cd "$srcdir/$pkgname"
	git describe --long --tags | sed 's/^v//; s/-/./g'
}

# _verdandi_node_pin <verdandi checkout>: the Node version the checkout's sidecar build pins
# (apps/claude-sidecar/node-pin.json's "version"), or nothing when the file is missing, is not JSON or
# names no vX.Y.Z version. node is a makedepend, so the JSON is read as JSON rather than by pattern.
_verdandi_node_pin() {
	node -e '
		const fs = require("fs");
		let pin;
		try { pin = JSON.parse(fs.readFileSync(process.argv[1], "utf8")); } catch (e) { process.exit(0); }
		const v = pin && pin.version;
		if (typeof v === "string" && /^v[0-9]+\.[0-9]+\.[0-9]+$/.test(v)) process.stdout.write(v);
	' "$1/apps/claude-sidecar/node-pin.json"
}

_verdandi_pin() {
	# The Verdandi revision this build's sidecar must match: the workspace pin, asserted
	# 40 hex -- the public repo always carries the full commit (never a
	# 7-hex abbreviation), so this is a sanity check on the published tree, not a
	# format conversion.
	_at_file=Cargo.toml
	_at_line=$(awk '/^\[workspace.dependencies\]/ { inside=1; next } /^\[/ { inside=0 } inside' Cargo.toml | grep -E '^claude-runtime-protocol[[:space:]]*=.*rev[[:space:]]*=' | head -n1)
	if [ -z "$_at_line" ]; then
		_at_file=agent/Cargo.toml
		_at_line=$(grep -E '^claude-runtime-protocol[[:space:]]*=.*rev[[:space:]]*=' "$_at_file" | head -n1)
	fi
	if [ -z "$_at_line" ]; then
		printf '==> ERROR: %s\n' "$_at_file has no claude-runtime-protocol dependency: not the Eitri tree this PKGBUILD expects" >&2
		return 1
	fi
	_verdandi_rev=$(printf '%s\n' "$_at_line" | sed -n 's/.*rev[[:space:]]*=[[:space:]]*"\([^"]*\)".*/\1/p')
	if ! printf '%s' "$_verdandi_rev" | grep -Eqx '[0-9a-f]{40}'; then
		printf '==> ERROR: %s\n' "$_at_file pins Verdandi at \"$_verdandi_rev\", which is not 40 hex: the public repo is expected to carry the full commit" >&2
		return 1
	fi
}

prepare() {
	cd "$srcdir/$pkgname"

	# Wire the neovide submodule to the local clone makepkg already fetched as a separate source=
	# entry, rather than fetching it a second time over the network.
	git submodule init
	git config submodule.neovide.url "$srcdir/neovide"
	git -c protocol.file.allow=always submodule update

	_verdandi_pin || return 1

	cd "$srcdir/verdandi"
	git checkout --quiet "$_verdandi_rev"

	# The sidecar build downloads exactly the Node its node-pin.json names and refuses any other
	# tarball, so a Verdandi that pins another Node than source= would fail much later, mid-build.
	_node_pin=$(_verdandi_node_pin "$srcdir/verdandi")
	if [ -z "$_node_pin" ]; then
		printf '==> ERROR: %s\n' "could not read the Node version out of Verdandi $_verdandi_rev's apps/claude-sidecar/node-pin.json: the sidecar build recipe may have moved" >&2
		return 1
	fi
	if [ "$_node_pin" != "v22.23.2" ]; then
		printf '==> ERROR: %s\n' "this PKGBUILD needs a Node bump: Verdandi $_verdandi_rev's node-pin.json pins $_node_pin, not the v22.23.2 in this PKGBUILD's source=" >&2
		return 1
	fi

	# git archive the checked-out Verdandi source (same shape as a real release's
	# verdandi-<rev7>-source.tar.gz), and a matching RELEASE for --build-sidecar-into to check its
	# inputs against (packaging/install.sh's own resolve_setup_release/parse_release; same fields
	# packaging/install.sh's synthesize_release_from_checkout writes, computed here directly since build() drives cargo itself rather
	# than going through --from-source's own per-user install flow).
	git archive --format=tar.gz -o "$srcdir/verdandi-source.tar.gz" HEAD
	_verdandi_sha=$(sha256sum "$srcdir/verdandi-source.tar.gz" | cut -d' ' -f1)
	_verdandi_rev7=${_verdandi_rev:0:7}

	cd "$srcdir/$pkgname"
	_eitri_version=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n1)
	_eitri_commit=$(git rev-parse HEAD)
	_fork_commit=$(git -C neovide rev-parse HEAD)
	_pins=packaging/pins.env
	_grpc_version=$(sed -n 's/^GRPC_TOOLS_VERSION=//p' "$_pins")
	_grpc_x64=$(sed -n 's/^GRPC_TOOLS_SHA256_linux_x64=//p' "$_pins")
	_grpc_arm64=$(sed -n 's/^GRPC_TOOLS_SHA256_linux_arm64=//p' "$_pins")
	_node_version=$(sed -n 's/^NODE_VERSION=//p' "$_pins")
	_node_x64=$(sed -n 's/^NODE_SHA256_linux_x64=//p' "$_pins")
	_node_arm64=$(sed -n 's/^NODE_SHA256_linux_arm64=//p' "$_pins")
	_nvim_version=$(sed -n 's/^NVIM_VERSION=//p' "$_pins")
	_nvim_sha=$(sed -n 's/^NVIM_SHA256_linux_x86_64=//p' "$_pins")
	_contract=packaging/sidecar-contract.env
	if [ -f "$_contract" ]; then
		_sidecar_version=$(sed -n 's/^SIDECAR_VERSION=//p' "$_contract")
		_sidecar_major=$(sed -n 's/^SIDECAR_PROTOCOL_MAJOR=//p' "$_contract")
		_sidecar_caps=$(sed -n 's/^SIDECAR_REQUIRED_CAPABILITIES=//p' "$_contract")
	fi
	{
		printf 'EITRI_VERSION=%s\n' "$_eitri_version"
		printf 'EITRI_COMMIT=%s\n' "$_eitri_commit"
		printf 'NEOVIDE_FORK_COMMIT=%s\n' "$_fork_commit"
		printf 'VERDANDI_REV=%s\n' "$_verdandi_rev"
		printf 'VERDANDI_SOURCE=verdandi-%s-source.tar.gz\n' "$_verdandi_rev7"
		printf 'VERDANDI_SOURCE_SHA256=%s\n' "$_verdandi_sha"
		if [ -f "$_contract" ]; then
			printf 'SIDECAR_VERSION=%s\n' "$_sidecar_version"
			printf 'SIDECAR_PROTOCOL_MAJOR=%s\n' "$_sidecar_major"
			printf 'SIDECAR_REQUIRED_CAPABILITIES=%s\n' "$_sidecar_caps"
		fi
		printf 'GRPC_TOOLS_VERSION=%s\n' "$_grpc_version"
		printf 'GRPC_TOOLS_SHA256_linux_x64=%s\n' "$_grpc_x64"
		printf 'GRPC_TOOLS_SHA256_linux_arm64=%s\n' "$_grpc_arm64"
		printf 'NODE_VERSION=%s\n' "$_node_version"
		printf 'NODE_SHA256_linux_x64=%s\n' "$_node_x64"
		printf 'NODE_SHA256_linux_arm64=%s\n' "$_node_arm64"
		printf 'NVIM_VERSION=%s\n' "$_nvim_version"
		printf 'NVIM_SHA256_linux_x86_64=%s\n' "$_nvim_sha"
	} >"$srcdir/release-for-sidecar.env"

	# Arch's Rust package guidelines name no cargo home, so the crates go where the builder's cargo keeps
	# them (~/.cargo unless CARGO_HOME says otherwise), as for most AUR packages.
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"

	# The Skia archive skia-bindings links against, named and hashed in this tree's own
	# packaging/pins.env.
	_skia_url=$(sed -n 's/^SKIA_BINARIES_URL_UPSTREAM=//p' "$_pins")
	_skia_sha=$(sed -n 's/^SKIA_BINARIES_SHA256=//p' "$_pins")
	_skia_name=${_skia_url##*/}
	curl -fsSL -o "$srcdir/$_skia_name" "$_skia_url"
	printf '%s  %s\n' "$_skia_sha" "$srcdir/$_skia_name" | sha256sum -c -
}

build() {
	unset EITRI_SERVER_SHA256
	cd "$srcdir/$pkgname"
	# Arch's Rust package guidelines: the target directory is the build directory's, whatever the
	# builder's own cargo configuration says (package() reads target/release). Its Node.js guidelines:
	# npm's cache goes under $srcdir, not the builder's home -- here for the web bundles' npm ci in
	# shell's build script. makepkg keeps $srcdir between runs unless it is cleaned, so a rebuild reuses it.
	export CARGO_TARGET_DIR=target
	export npm_config_cache="$srcdir/npm-cache"
	_skia_url=$(sed -n 's/^SKIA_BINARIES_URL_UPSTREAM=//p' packaging/pins.env)
	_skia_name=${_skia_url##*/}
	# The sidecar, from the Verdandi clone prepare() checked out and archived -- the same
	# --build-sidecar-into entry point eitri-bin's build() uses (the sidecar recipe exists once). Most
	# of its time is npm fetching the Agent SDK (~120 MB), so it builds beside cargo rather than after
	# it; its output is kept and printed once cargo is done. It runs in a process group of its own
	# (setsid, which here keeps the job's pid), so a failed cargo stops it and everything under it.
	# Its slow part says nothing about how long it takes, so this one line does, as in eitri-bin.
	# XDG_CACHE_HOME puts the sidecar build's work directory, its unpacked Node and the npm cache it keeps
	# under $srcdir too.
	msg2 "Installing the Claude Agent SDK and building the sidecar beside the compile (1-3 min)"
	XDG_CACHE_HOME="$srcdir/cache" setsid sh packaging/install.sh \
		--build-sidecar-into "$srcdir/sidecar" \
		--node "$srcdir/node-v22.23.2-linux-x64.tar.xz" \
		--verdandi-source "$srcdir/verdandi-source.tar.gz" \
		--release-file "$srcdir/release-for-sidecar.env" >"$srcdir/sidecar-build.log" 2>&1 &
	_sidecar_pid=$!
	if ! SKIA_BINARIES_URL="file://$srcdir/$_skia_name" \
		cargo build --frozen --release -p shell -p agent -p eitri-server --bins; then
		kill -TERM -- "-$_sidecar_pid" 2>/dev/null || :
		wait "$_sidecar_pid" || :
		return 1
	fi
	_sidecar_rc=0
	wait "$_sidecar_pid" || _sidecar_rc=$?
	cat "$srcdir/sidecar-build.log"
	return "$_sidecar_rc"
}

package() {
	cd "$srcdir/$pkgname"

	# Two layouts of the public tree: one with its crates under crates/ (0.5), and the one before it, which
	# keeps the integrations at the top and has no eitri-tui-hook and no Markdown desktop entries. Only
	# crates/ decides, so a 0.5 tree that lacks one of them fails here instead of packaging less.
	local _integrations=integrations _has_05=1
	if [ ! -d crates ]; then
		_integrations=.
		_has_05=0
	fi

	install -d "$pkgdir/usr/lib/eitri"
	install -m0755 "target/release/shell" "$pkgdir/usr/lib/eitri/shell"
	install -m0755 "target/release/eitri-tmux-shim" "$pkgdir/usr/lib/eitri/eitri-tmux-shim"
	install -m0755 "target/release/eitri-run-guard" "$pkgdir/usr/lib/eitri/eitri-run-guard"
	install -m0755 "target/release/eitri-editor-bridge" "$pkgdir/usr/lib/eitri/eitri-editor-bridge"
	install -m0755 "target/release/eitri-server" "$pkgdir/usr/lib/eitri/eitri-server"
	install -m0755 "target/release/eitri-claude-handoff" "$pkgdir/usr/lib/eitri/eitri-claude-handoff"
	if [ "$_has_05" = 1 ]; then
		install -m0755 "target/release/eitri-tui-hook" "$pkgdir/usr/lib/eitri/eitri-tui-hook"
	fi
	install -m0755 "packaging/install.sh" "$pkgdir/usr/lib/eitri/eitri-setup"
	install -m0644 "$srcdir/release-for-sidecar.env" "$pkgdir/usr/lib/eitri/RELEASE"
	install -m0755 "$srcdir/sidecar/verdandi-claude-sidecar" "$pkgdir/usr/lib/eitri/verdandi-claude-sidecar"
	install -m0644 "$srcdir/sidecar/verdandi-claude-sidecar.rev" "$pkgdir/usr/lib/eitri/verdandi-claude-sidecar.rev"

	install -Dm0755 "packaging/eitri.launcher.sh" "$pkgdir/usr/bin/eitri"
	# The desktop entry is named by the application id (it replaced eitri.desktop, which an upgrade drops
	# by this package no longer listing it), and the icon is every file of packaging/icons/hicolor.
	install -Dm0644 "packaging/cn.huntergrey.eitri.desktop" \
		"$pkgdir/usr/share/applications/cn.huntergrey.eitri.desktop"
	# The panel's own entry (`eitri panel`), and the nvim plugin that adds :EitriPanel.
	install -Dm0644 "packaging/cn.huntergrey.eitri.Panel.desktop" \
		"$pkgdir/usr/share/applications/cn.huntergrey.eitri.Panel.desktop"
	install -Dm0644 "packaging/cn.huntergrey.eitri.Page.desktop" \
		"$pkgdir/usr/share/applications/cn.huntergrey.eitri.Page.desktop"
	if [ "$_has_05" = 1 ]; then
		install -Dm0644 "packaging/cn.huntergrey.eitri.Markdown.desktop" \
			"$pkgdir/usr/share/applications/cn.huntergrey.eitri.Markdown.desktop"
		install -Dm0644 "packaging/cn.huntergrey.eitri.Md.desktop" \
			"$pkgdir/usr/share/applications/cn.huntergrey.eitri.Md.desktop"
	fi
	local _icon _plugin _ext _pf
	while IFS= read -r _plugin; do
		install -Dm0644 "$_integrations/nvim/eitri.nvim/$_plugin" "$pkgdir/usr/share/eitri/nvim/eitri.nvim/$_plugin"
	done < <(cd "$_integrations/nvim/eitri.nvim" && find . -type f | sed 's#^\./##' | LC_ALL=C sort)
	# The GNOME Shell extension a companion panel on GNOME uses: an explicit list of the four files the shell loads, so
	# the checkout's testing.js, README.md and test/ never ride along.
	for _ext in metadata.json extension.js direction.js policy.js; do
		install -Dm0644 "$_integrations/gnome-extension/$_ext" "$pkgdir/usr/share/gnome-shell/extensions/eitri@huntergrey.cn/$_ext"
	done
	while IFS= read -r _icon; do
		install -Dm0644 "packaging/icons/$_icon" "$pkgdir/usr/share/icons/$_icon"
	done < <(cd packaging/icons && find hicolor -type f | LC_ALL=C sort)
	# Each bundled plugin keeps its manifest and built site at the same relative paths.
	local _plugin_name
	for _plugin_name in markdown agents-strips agents-top agents-pass; do
		if [ ! -f "plugins/$_plugin_name/web/dist/index.html" ]; then
			echo "plugins/$_plugin_name/web/dist/index.html was not built" >&2
			return 1
		fi
		install -Dm0644 "plugins/$_plugin_name/eitri-plugin.toml" "$pkgdir/usr/share/eitri/plugins/$_plugin_name/eitri-plugin.toml"
		while IFS= read -r _pf; do
			install -Dm0644 "plugins/$_plugin_name/web/dist/$_pf" "$pkgdir/usr/share/eitri/plugins/$_plugin_name/web/dist/$_pf"
		done < <(cd "plugins/$_plugin_name/web/dist" && find . -type f ! -name .inputs-sha256 | sed 's#^\./##' | LC_ALL=C sort)
	done

	# This tree's own LICENSE and NOTICE, plus the built SDK's and Node's licences. No
	# THIRD-PARTY-LICENSES/SOURCE is written here at all -- unlike packaging/install.sh's own
	# from_source_stage, which writes both as an explanatory placeholder file
	# (packaging/install.sh:2097-2109), this locally-built, non-conveyed AUR package omits the
	# generated third-party attribution outright rather than shipping a placeholder saying so.
	install -d "$pkgdir/usr/share/licenses/$pkgname"
	install -m0644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -m0644 "NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
	# The icon is the Eitri logo, which LICENSE's MIT does not cover: its CC BY 4.0 notice (and the credit
	# for the colours) travels with it.
	install -m0644 "packaging/icons/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-icon"
	if [ -f "$srcdir/sidecar/LICENSE.md" ]; then
		install -m0644 "$srcdir/sidecar/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
	fi
	if [ -f "$srcdir/sidecar/NODE-LICENSE" ]; then
		install -m0644 "$srcdir/sidecar/NODE-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/NODE-LICENSE"
	fi
}
