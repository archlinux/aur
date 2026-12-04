# Maintainer: Eli Fereira <eli@fereira.net>

pkgname=colibri-social-git
pkgver=0.7.6.r1555.5e15d941
pkgrel=1
pkgdesc="Call, chat, and hang out on a platform built for you!"
url="https://github.com/colibri-social/colibri.social"
arch=('x86_64')
license=('MIT')
options=('!lto')
conflicts=(
  'colibri-social'
  'colibri-social-bin'
)
depends=(
  'gtk3'
  'glib2'
  'gdk-pixbuf2'
  'cairo'
  'pango'
  'hicolor-icon-theme'
  'at-spi2-core'
  'nspr'
  'nss'
  'libcups'
  'alsa-lib'
  'libpipewire'
  'libdrm'
  'mesa'
  'libxkbcommon'
  'libxcomposite'
  'libxdamage'
  'libxrandr'
)
makedepends=(
  'git'
  'nodejs'
  'pnpm'
  'rust'
  'cargo'
)
source=(
  "git+https://github.com/colibri-social/colibri.social.git#branch=main"
)
sha256sums=('SKIP')

_srcdir="colibri.social"
_semver="$(cd "${_srcdir}" && git describe --tags --abbrev=0 | sed 's/v//')+aur.$(cd "${_srcdir}" && git rev-parse --short=8 HEAD)"
pkgver() {
  cd "${_srcdir}" || return 1
  printf "$(git describe --tags --abbrev=0 | sed 's/v//').r$(git rev-list --count HEAD).$(git rev-parse --short=8 HEAD)"
}

prepare() {
  cd "${srcdir}/${_srcdir}"

  # Upstream leaves tauri.conf.json and Cargo.toml on a pre-release version
  # between releases; sync them to the packaged version so the bundle and the
  # app both report ${pkgver}.
  #
  node packages/wrapper/scripts/set-version.mjs "${_semver}"

  # Disable creation of updater artifacts
  sed -i -E 's/^([[:space:]]*"createUpdaterArtifacts"[[:space:]]*:[[:space:]]*)true/\1false/' \
    packages/wrapper/src-tauri/tauri.conf.json

  # The updater capability must go away when the `updater` Cargo feature is
  # disabled, otherwise tauri-build rejects the unknown permission.
  rm -f packages/wrapper/src-tauri/capabilities/updater.json

  # cef-dll-sys copies the CEF runtime files three levels above OUT_DIR, which
  # is target/release under cargo's old build layout but target/release/build
  # under the nested layout used by cargo 1.100+. Tauri's beforeBundleCommand
  # and bundle.files expect them in target/release, so stage them first.
  cat > packages/wrapper/scripts/stage-cef.mjs <<'EOF'
import { cpSync, existsSync } from "node:fs";
import { join } from "node:path";

const release = "src-tauri/target/release";
const names = [
  "libcef.so",
  "libEGL.so",
  "libGLESv2.so",
  "libvk_swiftshader.so",
  "libvulkan.so.1",
  "vk_swiftshader_icd.json",
  "icudtl.dat",
  "v8_context_snapshot.bin",
  "resources.pak",
  "chrome_100_percent.pak",
  "chrome_200_percent.pak",
  "locales",
];

if (!existsSync(join(release, "libcef.so"))) {
  const build = join(release, "build");
  if (!existsSync(join(build, "libcef.so"))) {
    console.error("stage-cef: libcef.so is missing from " + release);
    process.exit(1);
  }
  for (const name of names) {
    cpSync(join(build, name), join(release, name), { recursive: true });
  }
}
EOF
  sed -i 's#strip --strip-unneeded src-tauri/target/release/libcef.so#node scripts/stage-cef.mjs \&\& strip --strip-unneeded src-tauri/target/release/libcef.so#' \
    packages/wrapper/src-tauri/tauri.linux.conf.json
}

build() {
  cd "${srcdir}/${_srcdir}"

  # Use sharp's prebuilt binaries rather than compiling against a system
  # libvips, which may be an incompatible version.
  export SHARP_IGNORE_GLOBAL_LIBVIPS=1

  # Disables the Sentry SDK and, through scripts/tauri.mjs, builds the Rust
  # crate with --no-default-features: no telemetry and no built-in updater
  export DISABLE_SENTRY=1

  pnpm install --frozen-lockfile
  pnpm --filter @colibri-social/wrapper tauri build --bundles deb --no-sign
}

package() {
  cd "${srcdir}/${_srcdir}"

  cp -a -- "packages/wrapper/src-tauri/target/release/bundle/deb/Colibri Social_${_semver}_amd64/data/." "${pkgdir}/"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Disable autoupdates
  sed -i 's/^Exec=colibri-social/Exec=colibri-social --no-update-check/' \
    "${pkgdir}/usr/share/applications/Colibri Social.desktop"
}
