# Maintainer: Ivan Shapovalov <intelfx@intelfx.name>
# Contributor: Thomas Scholtes <geigerzaehler@axiom.fm>

pkgname=radicle-desktop-git
pkgver=0.12.0.r9.gf922e9415
pkgrel=1
pkgdesc='Radicle desktop app (Git version)'
arch=('x86_64')
url='https://desktop.radicle.dev/'
license=('GPL-3.0-only')
depends=(
  'libgit2' 'libgit2.so'
  # See https://v2.tauri.app/distribute/aur/#building-from-source
  'cairo'
  'desktop-file-utils'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup'
  'pango'
  'webkit2gtk-4.1'
)
makedepends=(
  'git'
  'jq'
  # See https://v2.tauri.app/distribute/aur/#building-from-source
  'openssl'
  'appmenu-gtk-module'
  'libappindicator-gtk3'
  'librsvg'
  'cargo'
  'cargo-tauri'
  'npm'
  'pnpm'
  'nodejs'
)
source=("radicle-desktop::git+https://seed.radicle.dev/z4D5UCArafTzTQpDZNQRuqswh3ury.git")
sha256sums=('SKIP')

pkgver() {
	cd radicle-desktop

	# this project does not use git tags for versioning; sunrise by hand
	local version tag count rev
	version="$(jq -r '.version' crates/radicle-tauri/tauri.conf.json)"
	tag="$(git log -1 --format=%H -G '"version"' -- crates/radicle-tauri/tauri.conf.json)"
	count="$(git rev-list --count "$tag..")"
	rev="$(git rev-parse --short HEAD)"
	if (( count > 0 )); then
		printf "%s.r%s.g%s\n" "$version" "$count" "$rev"
	else
		printf "%s\n" "$version"
	fi
}

prepare() {
  cd radicle-desktop

  # use cargo-tauri rather than downloading random blobs off Internet
  sed -r '\|@tauri-apps/cli|d' \
    -i package.json

  pnpm import
  pnpm install \
    --dangerously-allow-all-builds
  cargo fetch --locked --target "$(rustc --print host-tuple)"

  # disable ad-hoc pre-build script (we do it by hand in build(), see below)
  # inject version (transform $pkgver to be valid semver, as required by Tauri)
  # FIXME: we're transforming post-releases to pre-releases, this is not exactly right
  local semver="$pkgver"
  semver="${semver/.r/-dev.}"
  semver="${semver/.g/+}"
  jq -n '{}
    | (.build.beforeBuildCommand |= "")
    | (.version |= $semver)
  ' \
    --arg semver "$semver" \
    >tauri.conf.arch.json
}

build() {
  cd radicle-desktop

  # _Disable_ cross-toolchain LTO because we are using different toolchains
  # for C/C++ and Rust code (i.e., LLVM LTO is incompatible with GCC LTO).
  # In this project, C/C++ code is linked into Rust code. Therefore, apply
  # a workaround to force generation of normal object code on C side:
  CFLAGS+=" -ffat-lto-objects"
  CXXFLAGS+=" -ffat-lto-objects"

  export LIBGIT2_NO_VENDOR=1

  pnpm run build -- --mode production
  cargo tauri build \
    --bundles deb \
    --config tauri.conf.arch.json
}

package() {
  depends+=(
    radicle-node
  )

  cd radicle-desktop
  cp -vdR --preserve=mode,timestamps \
    target/release/bundle/deb/*/data \
    -T "$pkgdir"
}
