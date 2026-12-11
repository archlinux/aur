# Maintainer: xpufx <github@xpufx.com>
pkgname=paseo-cli-git
pkgver=0.13.0.r1473.g4f65e6b3c
pkgrel=2
# Publish targets: aur + Arch release + Debian release (opt-in per format).
_publish_targets="aur github-arch github-deb"
# Debian runtime deps for the fpm conversion, translated from depends:
#   glibc->libc6, gcc-libs->libgcc-s1 + libstdc++6 (bundled native node
#   addons link libgcc_s/libstdc++), nodejs->nodejs, bash->bash. Upstream
#   wants Node >=22; no Debian stable / Ubuntu LTS repo carries that, so
#   the version pin stays Arch-only rather than make the .deb uninstallable
#   on deb-smoke.
_deb_depends=('libc6' 'libgcc-s1' 'libstdc++6' 'nodejs' 'bash')
# Debian variant-exclusion for the fpm conversion (#61): all six paseo-*
# .debs ship /usr/bin/paseo and are mutually exclusive. Arch-only names
# (paseo, paseo-bin, ...) have no .deb counterpart, so the Debian list names
# the concrete sibling .debs plus the shared `paseo` virtual instead of
# reusing the Arch conflicts array verbatim.
_deb_provides=('paseo')
_deb_conflicts=('paseo-cli-edge' 'paseo-cli-git-bin' 'paseo-desktop-bin-edge' 'paseo-desktop-git' 'paseo-desktop-git-bin' 'paseo')
pkgdesc='Command-line interface for controlling Paseo AI coding agents (git - built from main)'
arch=('x86_64' 'aarch64')
url='https://github.com/getpaseo/paseo/tree/main/packages/cli'
license=('Apache-2.0')
depends=('nodejs>=22' 'bash' 'glibc' 'gcc-libs')
makedepends=('git' 'npm')
provides=('paseo' 'paseo-cli' 'paseo-cli-git')
conflicts=('paseo' 'paseo-bin' 'paseo-appimage' 'paseo-cli-bun' 'paseo-cli' 'paseo-cli-edge' 'paseo-cli-git-bin' 'paseo-desktop-bin-edge' 'paseo-desktop-git' 'paseo-desktop-git-bin')
source=('paseo::git+https://github.com/getpaseo/paseo.git#branch=main')
sha256sums=('SKIP')
options=('!strip')

pkgver() {
	cd "$srcdir/paseo"
	# --match 'v[0-9]*': only mainline version tags. Upstream also tags
	# per-platform releases (desktop-windows-*, android-*) at the same
	# commits; without this, describe picks e.g. desktop-windows-v0.8.0
	# and the pkgver comes out as desktop.windows....
	if git describe --long --tags --match 'v[0-9]*' >/dev/null 2>&1; then
		git describe --long --tags --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
	else
		printf "0.0.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
	fi
}

prepare() {
	cd "$srcdir/paseo"
	npm_config_cache="$srcdir/npm-cache" npm ci
}

build() {
	cd "$srcdir/paseo"
	npm run build:server
}

package() {
	# Like paseo-cli-edge: npm install --omit=dev the local built CLI into /usr/lib/paseo-cli-git
	# This is exactly what the -bin package does, but from source instead of registry tgz.
	# First pack the built CLI (after build:server it is publishable)
	cd "$srcdir/paseo/packages/cli"
	npm pack --silent
	_tgz=$(ls -t *.tgz | head -n1)
	npm install \
		--omit=dev \
		--no-audit \
		--no-fund \
		--cache "${srcdir}/npm-cache" \
		--prefix "${pkgdir}/usr/lib/${pkgname}" \
		"${srcdir}/paseo/packages/cli/${_tgz}"

	rm -f "${pkgdir}/usr/lib/${pkgname}/package.json" \
		"${pkgdir}/usr/lib/${pkgname}/package-lock.json"
	grep -rlZ '^#!.*node' "${pkgdir}/usr/lib/${pkgname}/node_modules" 2>/dev/null \
		| xargs -0 -r sed -i '1{/^#!/d}' || true
	find "${pkgdir}/usr/lib/${pkgname}/node_modules" -type f -perm /111 -exec chmod 644 {} + 2>/dev/null || true

	case "${CARCH}" in
		x86_64) _esbuild_arch=linux-x64 ;;
		aarch64) _esbuild_arch=linux-arm64 ;;
	esac
	chmod 755 "${pkgdir}/usr/lib/${pkgname}/node_modules/@esbuild/${_esbuild_arch}/bin/esbuild" 2>/dev/null || true

	install -Dm755 /dev/stdin "${pkgdir}/usr/bin/paseo" <<WRAPPER
#!/bin/sh
exec /usr/bin/node /usr/lib/${pkgname}/node_modules/@getpaseo/cli/bin/paseo "\$@"
WRAPPER

	rm -rf "${pkgdir}/usr/lib/${pkgname}/etc" "${pkgdir}/usr/etc" 2>/dev/null || true

	case "${CARCH}" in
		x86_64) _node_pty_prebuild=linux-x64 ;;
		aarch64) _node_pty_prebuild=linux-arm64 ;;
	esac
	while IFS= read -r -d '' _pty_prebuilds; do
		find "$_pty_prebuilds" -mindepth 1 -maxdepth 1 -type d ! -name "${_node_pty_prebuild}" -exec rm -rf {} +
	done < <(find "${pkgdir}/usr/lib/${pkgname}/node_modules" -type d -path '*/node-pty/prebuilds' -print0 2>/dev/null || true)

	chmod -R go-w "${pkgdir}/usr" 2>/dev/null || true
	find "${pkgdir}/usr" -type d -exec chmod 755 {} + 2>/dev/null || true

	install -Dm644 "$srcdir/paseo/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	# Standalone tarball for direct download (same tree, no pacman needed).
	# Lands at builddir root; pkg-build picks it up as an extra artifact.
	tar -czf "$startdir/${pkgname}-standalone-${pkgver}.tar.gz" -C "${pkgdir}" usr
}
