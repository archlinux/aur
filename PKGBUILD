# Maintainer: Aster1630 <support@aetherassembly.org>

# Compiles the tagged release on this machine. driftleaf-bin installs the same version
# from the prebuilt release .deb instead.
pkgname=driftleaf
pkgver=0.9.3
pkgrel=1
# The @aetherAssembly/ui version in Driftleaf's package-lock.json at this tag.
_uiver=1.0.5
pkgdesc="A local-first encrypted notes, graph, and database app"
arch=('x86_64' 'aarch64')
url="https://github.com/AetherAssembly/Driftleaf"
license=('AGPL-3.0-or-later')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gstreamer' 'gtk3' 'hicolor-icon-theme'
         'libappindicator-gtk3' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
makedepends=('cargo' 'cmake' 'git' 'nodejs' 'npm')
conflicts=('driftleaf-bin')
# makepkg's LTO flags produce C objects (SQLite, aws-lc) that Rust's linker cannot use.
options=('!lto')
source=("${pkgname}::git+${url}.git#tag=v${pkgver}"
        "aether-packages::git+https://github.com/AetherAssembly/aether-packages.git#tag=v${_uiver}")
sha256sums=('efe7f3a3a8a2f271f03becb8e7b60f514cda893f743cdeb10f3c2b01f164cc61'
            '410949741ca2cf0ab3b4a92ff8255d1a096bbb49e276e264636153df6993e1c6')

_environment() {
  # Keep every download inside the build directory.
  export npm_config_cache="${srcdir}/npm-cache"
  export CARGO_HOME="${srcdir}/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  # Keep build paths out of the binary.
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}=/usr/src/${pkgname}"
  export CFLAGS="${CFLAGS} -ffile-prefix-map=${srcdir}=/usr/src/${pkgname}"
  export CXXFLAGS="${CXXFLAGS} -ffile-prefix-map=${srcdir}=/usr/src/${pkgname}"
}

prepare() {
  _environment
  cd "${pkgname}"

  local locked
  locked=$(node -p 'require("./package-lock.json").packages["node_modules/@aetherAssembly/ui"].version')
  if [[ "${locked}" != "${_uiver}" ]]; then
    echo "Driftleaf ${pkgver} needs @aetherAssembly/ui ${locked}: update _uiver" >&2
    return 1
  fi

  # GitHub Packages, where @aetherAssembly/ui is published, needs a login even for public
  # packages. Take it out of the dependency list; build() compiles it from source.
  node -e '
    const fs = require("fs");
    for (const file of ["package.json", "package-lock.json"]) {
      const json = JSON.parse(fs.readFileSync(file, "utf8"));
      delete (json.packages ? json.packages[""] : json).dependencies["@aetherAssembly/ui"];
      if (json.packages) delete json.packages["node_modules/@aetherAssembly/ui"];
      fs.writeFileSync(file, JSON.stringify(json, null, 2));
    }'
  npm ci --no-audit --no-fund
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml \
    --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  _environment
  export CARGO_NET_OFFLINE=true
  cd "${pkgname}"

  local ui="${srcdir}/aether-packages/packages/ui"
  ln -sfn "${PWD}/node_modules" "${srcdir}/aether-packages/node_modules"
  node_modules/.bin/tsc -p "${ui}/tsconfig.json"
  mkdir -p node_modules/@aetherAssembly/ui
  cp -r "${ui}"/{package.json,LICENSE,dist,src} node_modules/@aetherAssembly/ui/

  # Tauri's deb bundler lays out the installed files; package() copies that tree.
  npm run tauri -- build --bundles deb --config src-tauri/tauri.release.conf.json \
    --config '{"bundle":{"createUpdaterArtifacts":false}}'
}

package() {
  cd "${pkgname}"
  cp -r src-tauri/target/release/bundle/deb/Driftleaf_"${pkgver}"_*/data/usr "${pkgdir}/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
