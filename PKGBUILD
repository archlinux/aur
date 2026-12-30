# Maintainer: Matt Harrison <matt@harrison.us.com>
# Contributor: maria-rcks <maria at kuuro dot net> (t3code-bin)

# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=t3code
pkgver=0.1.18
pkgrel=1
# Must be the major version of "electron" in apps/desktop/package.json.
_electron=electron44
pkgdesc='Desktop control surface for local coding agents'
arch=('x86_64' 'aarch64')
url='https://github.com/pingdotgg/t3code'
license=('MIT')
depends=(
  "$_electron"
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libsecret'
  'libstdc++'
  'xdg-utils'
)
makedepends=(
  'git'
  'imagemagick'
  'nodejs'
  'pnpm'
  'python'
  'rust'
)
optdepends=(
  'openai-codex: use the system-installed Codex CLI'
  'vulkan-icd-loader: GPU acceleration for local speech recognition'
)
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'system-electron.patch'
        't3code.desktop')
b2sums=('36f98dd1d4699fcf7608cbe2a4e10a84c537b200abcd252483fb5f686f4123e40f2016ca8763036028a2889445c777d3c9475e31b80a9e41d077d6b25838fc83'
        '2b81cded76563428811e481a9afa18fcdf9d1f6eadf0420e8fb47d4d640d399f511417d0f8f425b05dca13fc15d52ad1c12928bc2f510a83c758e987536aa05e'
        'da17c0afa9563932eefc8825cbbc1ecec798bbbf65631789bd2a3aa64ade41ce48c5d27dc94eb8a559997aecf885139e5b1023b5b65b0dca1912238f4ad885fa')

_env() {
  # Keep downloads inside $srcdir.
  export CARGO_HOME="$srcdir/cargo-home"
  export pnpm_config_store_dir="$srcdir/pnpm-store"
  # Use the packaged pnpm rather than downloading the version upstream pins.
  export pnpm_config_pm_on_fail=ignore
  # Compile node-pty against the system Node headers instead of using its prebuilt binary.
  export npm_config_build_from_source=true
  export npm_config_nodedir=/usr
  # The upstream scripts ask git for a commit; don't let them find the packaging repository's.
  export GIT_CEILING_DIRECTORIES="$srcdir"
}

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 -i "$srcdir/system-electron.patch"

  # Upstream's documented way to give source builds the same public T3 Connect identifiers
  # as the official releases. Without it, T3 Connect is disabled.
  cp .env.example .env

  _env
  pnpm install --frozen-lockfile \
    --filter @t3tools/monorepo \
    --filter '@t3tools/desktop...' \
    --filter 't3...' \
    --filter '@t3tools/web...' \
    --filter '@t3tools/scripts...'

  local crate
  for crate in resource-monitor kde-snap-shot hyprland-snap-shot; do
    cargo fetch --locked --manifest-path "native/$crate/Cargo.toml" \
      --target "$CARCH-unknown-linux-gnu"
  done
}

build() {
  cd "$pkgname-$pkgver"
  _env
  export CARGO_NET_OFFLINE=true
  # Keep build paths out of the Rust helpers.
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/build"
  export T3CODE_DESKTOP_ELECTRON_DIST="/usr/lib/$_electron"
  local arch=x64
  [[ $CARCH == aarch64 ]] && arch=arm64

  pnpm exec node scripts/build-desktop-artifact.ts \
    --platform linux --target dir --arch "$arch" \
    --build-version "$pkgver" --output-dir "$srcdir/release" --verbose
}

package() {
  cd "$pkgname-$pkgver"
  local unpacked=("$srcdir"/release/linux*-unpacked)

  # Everything except the Electron runtime, which the electron package provides.
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -a --no-preserve=ownership "${unpacked[0]}/resources/." "$pkgdir/usr/lib/$pkgname/"
  rm "$pkgdir/usr/lib/$pkgname/default_app.asar"
  # The generated compile cache is only readable by the build user.
  chmod -R u=rwX,go=rX "$pkgdir/usr/lib/$pkgname"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/t3code" <<EOF
#!/bin/sh
# Tells the app it runs on a shared Electron, and what desktop entries should launch.
export T3CODE_DESKTOP_LAUNCHER_PATH=/usr/bin/t3code
exec $_electron /usr/lib/$pkgname/app.asar "\$@"
EOF
  ln -s t3code "$pkgdir/usr/bin/t3-code-desktop"

  install -Dm644 "$srcdir/t3code.desktop" -t "$pkgdir/usr/share/applications"

  local size
  for size in 16 22 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps"
    magick assets/prod/black-universal-1024.png -resize "${size}x$size" \
      "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/t3code.png"
  done

  install -Dm644 apps/desktop/resources/linux/com.t3tools.t3code.metainfo.xml \
    -t "$pkgdir/usr/share/metainfo"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
