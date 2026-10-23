# Maintainer: Ivan Shapovalov <intelfx@intelfx.name>
# Contributor: Thomas Scholtes <geigerzaehler@axiom.fm>

pkgname=radicle-desktop-git
pkgver=0.28.0.r1046.g45b3ac690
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
_node="seed.radicle.dev"
_rid="rad:z4V1sjrXqjvFdnCUbxPFqd5p4DtH5"
url="https://app.radicle.dev/nodes/$_node/$_rid"
source=(
  # radicle-desktop is maintained in radicle-explorer's repository
  "radicle-explorer::git+https://$_node/${_rid#rad:}.git"
)
sha256sums=('SKIP')

pkgver() {
  cd radicle-explorer

  git describe --long --tags | sed -r 's#^releases/##; s/^v//; s/-rc\./rc/; s/[^-]*-g/r&/; s/-/./g'
}

prepare() {
  cd radicle-explorer/desktop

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
  cd radicle-explorer/desktop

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

  cd radicle-explorer/desktop
  cp -vdR --preserve=mode,timestamps \
    target/release/bundle/deb/*/data \
    -T "$pkgdir"
}
