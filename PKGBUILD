# Maintainer: Loong <xiaoyueban@nmgjg.com.cn>
# SPDX-License-Identifier: 0BSD
# Community package, maintained in my spare time. Co-maintainers and handovers
# welcome: leave an AUR comment or email me. If inactive, please follow the
# standard AUR orphan request process.

pkgname=hermes-light-git
pkgver=r1798266494.gfa0f875fe4
pkgrel=1
pkgdesc='Remote-only Hermes Agent desktop client (unofficial Light build from main)'
arch=('x86_64' 'aarch64')
url='https://github.com/NousResearch/hermes-agent'
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'hicolor-icon-theme' 'libcups' 'libdrm' 'libnotify' 'libsecret' 'libx11'
         'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxrandr' 'libxss' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'xdg-utils')
options=('!strip' '!debug' '!lto')
makedepends=('git' 'nodejs>=26' 'npm' 'python')
provides=('hermes-light')
conflicts=('hermes-light')
source=("git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd hermes-agent
  git log -1 --format='r%ct.g%h' --abbrev=10
}

prepare() {
  cd hermes-agent
  # The root install guard accepts only the pnpm release pinned by upstream.
  local pnpmver checksum cpu=x64
  [[ $CARCH != aarch64 ]] || cpu=arm64
  pnpmver=$(node -p "require('./pm/lock.json').packages.pnpm.version")
  [[ $pnpmver =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || return 1
  checksum=$(node -p "require('./pm/lock.json').packages.pnpm.artifacts['linux-'+process.arch].find(a=>a.url==='https://registry.npmjs.org/@pnpm/exe.linux-$cpu/-/exe.linux-$cpu-$pnpmver.tgz').sha256")
  [[ $checksum =~ ^[a-f0-9]{64}$ ]] || return 1
  curl -fL --retry 3 --proto '=https' -o "$srcdir/pnpm.tgz" \
    "https://registry.npmjs.org/@pnpm/exe.linux-$cpu/-/exe.linux-$cpu-$pnpmver.tgz"
  printf '%s  %s\n' "$checksum" "$srcdir/pnpm.tgz" | sha256sum -c -
  mkdir -p "$srcdir/pm"
  bsdtar -xf "$srcdir/pnpm.tgz" --strip-components=1 -C "$srcdir/pm"
  [[ -x "$srcdir/pm/pnpm" ]] || return 1
}

build() {
  cd hermes-agent
  export PATH="$srcdir/pm:$PATH" HERMES_DESKTOP_VARIANT=light CI=true
  export npm_config_cache="$srcdir/npm-cache" pnpm_config_store_dir="$srcdir/pnpm-store"
  pnpm install --frozen-lockfile --filter '{./apps/desktop}...' --filter '{./web}...' --filter .
  node scripts/build/electron-runtime.mjs --source "$PWD"
  cd apps/desktop
  pnpm run pack
}

package() {
  cd hermes-agent/apps/desktop
  local out=release/linux-unpacked app=com.nousresearch.hermes-light
  [[ $CARCH != aarch64 ]] || out=release/linux-arm64-unpacked
  [[ -x "$out/Hermes Light" && ! -e "$out/resources/agent-payload" ]] || return 1
  grep -q '"payload": "light"' "$out/resources/install-stamp.json" || return 1
  grep -q '"updateMechanism": "external"' "$out/resources/install-stamp.json" || return 1
  install -d "$pkgdir/opt/hermes-light" "$pkgdir/usr/bin" "$pkgdir/usr/share/applications"
  cp -a "$out/." "$pkgdir/opt/hermes-light/"
  # This development-only freshness receipt embeds absolute build paths.
  rm -f "$pkgdir/opt/hermes-light/resources/app.asar.unpacked/dist/hermes-build.json"
  chmod 755 "$pkgdir/opt/hermes-light/chrome-sandbox"
  ln -s '/opt/hermes-light/Hermes Light' "$pkgdir/usr/bin/hermes-light"
  install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/$app.png"
  install -Dm644 ../../LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cat > "$pkgdir/usr/share/applications/$app.desktop" <<EOF
[Desktop Entry]
Name=Hermes Light (Git)
Comment=Connect to a remote Hermes Agent
Exec=hermes-light %U
Icon=$app
Terminal=false
Type=Application
StartupWMClass=$app
Categories=Development;
EOF
}
