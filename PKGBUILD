# Maintainer: OldJobobo
pkgbase=splinterm
pkgname=('splinterm' 'splinterm-mcp')
pkgver=0.3.0
_upstream_ver=0.3.0
_commit=074a04d7d646bb937f90bb15576907bb8390368b
# Candidate template only; publish after verified GitHub release publication.
# Candidate tooling must bind the new archive checksum and source commit.
pkgrel=1
arch=('x86_64')
# Rust's linker needs native QuickJS objects. Disable makepkg's GCC LTO.
options=('!strip' '!lto')
url='https://github.com/ministry-of-taste/splinterm'
license=('MIT' 'Apache-2.0')
makedepends=(
  'cargo'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'hicolor-icon-theme'
  'libxkbcommon'
  'noto-fonts-cjk'
  'noto-fonts-emoji'
  'pixman'
  'pkgconf'
  'python'
  'rust'
  'ttf-jetbrains-mono-nerd'
  'wayland'
  'xdg-terminal-exec'
)
source=(
  "https://github.com/ministry-of-taste/splinterm/releases/download/v$_upstream_ver/$pkgbase-$_upstream_ver.tar.gz"
)
sha256sums=(
  '43808013e83cd3ecb01431b4bdca549b21709a512c7e1f1cd0fd30085cec3bbe'
)

prepare() {
  cd "$pkgbase-$_upstream_ver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgbase-$_upstream_ver"
  export SPLINTERM_BUILD_COMMIT=$_commit
  export SPLINTERM_BUILD_PROVENANCE=release-candidate
  export CARGO_TARGET_DIR=target
  export RUSTUP_TOOLCHAIN=stable
  # Keep source installs warning-free without discarding user compiler flags.
  export RUSTFLAGS="${RUSTFLAGS:+$RUSTFLAGS }-D warnings"
  cargo build --frozen --release \
    -p splinterm -p splinterd -p splinterm-relay -p splinterm-pty -p splinterm-mcp
}

package_splinterm() {
  pkgdesc='Persistent Wayland terminal for humans and bounded automation'
  depends=(
    'fontconfig'
    'freetype2'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libxkbcommon'
    'noto-fonts-cjk'
    'noto-fonts-emoji'
    'pixman'
    'python'
    'ttf-jetbrains-mono-nerd'
    'wayland'
    'xdg-terminal-exec'
  )
  optdepends=(
    'fcitx5: Wayland text-input support'
    'splinterm-mcp: explicitly configured MCP stdio adapter'
  )
  install=splinterm.install

  cd "$pkgbase-$_upstream_ver"
  install -Dm755 target/release/splinterm "$pkgdir/usr/bin/splinterm"
  install -Dm755 target/release/splinterd "$pkgdir/usr/bin/splinterd"
  install -Dm755 target/release/splinterm-relay "$pkgdir/usr/bin/splinterm-relay"
  install -Dm755 target/release/splinterm-pty-child "$pkgdir/usr/bin/splinterm-pty-child"
  python tools/package/generate-package-provenance.py \
    --commit "$_commit" \
    --provenance release-candidate \
    --version "$_upstream_ver" \
    --daemon "$pkgdir/usr/bin/splinterd" \
    --client "$pkgdir/usr/bin/splinterm" \
    --output "$pkgdir/usr/share/splinterm/package-provenance-v1.json"
  install -Dm755 dist/bin/splinterm-xdg-terminal-exec "$pkgdir/usr/bin/splinterm-xdg-terminal-exec"
  ln -s splinterm-xdg-terminal-exec "$pkgdir/usr/bin/splinterm-dojos"
  ln -s splinterm-xdg-terminal-exec "$pkgdir/usr/bin/splinterm-sessions"
  ln -s splinterm-xdg-terminal-exec "$pkgdir/usr/bin/splinterm-reopen"
  install -Dm755 tools/generate-omarchy-theme.py "$pkgdir/usr/bin/generate-omarchy-theme.py"
  install -Dm755 tools/automation/splinterm-dojo-picker.py \
    "$pkgdir/usr/bin/splinterm-dojo-picker"
  ln -s splinterm-dojo-picker "$pkgdir/usr/bin/splinterm-session-picker"

  install -Dm644 dist/applications/com.oldjobobo.splinterm.desktop \
    "$pkgdir/usr/share/applications/com.oldjobobo.splinterm.desktop"
  install -Dm644 dist/applications/com.oldjobobo.splinterm.remotes.desktop \
    "$pkgdir/usr/share/applications/com.oldjobobo.splinterm.remotes.desktop"
  install -Dm644 dist/metainfo/com.oldjobobo.splinterm.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.oldjobobo.splinterm.metainfo.xml"
  install -Dm644 dist/icons/com.oldjobobo.splinterm.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.oldjobobo.splinterm.svg"
  install -Dm644 dist/systemd/user/splinterd.service \
    "$pkgdir/usr/lib/systemd/user/splinterd.service"
  install -Dm644 dist/systemd/user/app-splinterm.slice \
    "$pkgdir/usr/lib/systemd/user/app-splinterm.slice"
  install -Dm755 dist/omarchy/omarchy-launch-screensaver \
    "$pkgdir/usr/lib/splinterm/integrations/omarchy-launch-screensaver"
  install -Dm644 dist/omarchy/screensaver.ini \
    "$pkgdir/usr/share/splinterm/omarchy/screensaver.ini"

  install -Dm644 README.md "$pkgdir/usr/share/doc/splinterm/README.md"
  install -Dm644 config/splinterm/config.ini "$pkgdir/usr/share/doc/splinterm/config.ini"
  install -Dm644 config/splinterm/presets.toml \
    "$pkgdir/usr/share/doc/splinterm/presets.example.toml"
  install -Dm644 config/splinterm/theme.json "$pkgdir/usr/share/doc/splinterm/theme.json"
  install -Dm644 dist/xdg-terminals.list "$pkgdir/usr/share/doc/splinterm/xdg-terminals.list"
  install -Dm644 docs/packaging.md "$pkgdir/usr/share/doc/splinterm/packaging.md"
  install -Dm644 docs/headless.md "$pkgdir/usr/share/doc/splinterm/headless.md"
  install -Dm644 docs/automation.md "$pkgdir/usr/share/doc/splinterm/automation.md"
  install -Dm644 docs/cli.md "$pkgdir/usr/share/doc/splinterm/cli.md"
  install -Dm644 docs/configuration.md "$pkgdir/usr/share/doc/splinterm/configuration.md"
  install -Dm644 docs/integrations.md "$pkgdir/usr/share/doc/splinterm/integrations.md"
  install -Dm644 docs/images.md "$pkgdir/usr/share/doc/splinterm/images.md"
  install -Dm644 docs/omarchy-tmux-reference.md \
    "$pkgdir/usr/share/doc/splinterm/omarchy-tmux-reference.md"
  install -Dm644 docs/presets.md "$pkgdir/usr/share/doc/splinterm/presets.md"
  install -Dm644 docs/remote.md "$pkgdir/usr/share/doc/splinterm/remote.md"
  install -Dm644 docs/usage.md "$pkgdir/usr/share/doc/splinterm/usage.md"
  install -Dm644 docs/accessibility.md "$pkgdir/usr/share/doc/splinterm/accessibility.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/splinterm/LICENSE"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/splinterm/THIRD_PARTY.md"
}

package_splinterm-mcp() {
  pkgdesc='Policy-scoped MCP stdio adapter for Splinterm'
  depends=("splinterm=$pkgver-$pkgrel" 'gcc-libs' 'glibc')

  cd "$pkgbase-$_upstream_ver"
  install -Dm755 target/release/splinterm-mcp "$pkgdir/usr/bin/splinterm-mcp"
  install -Dm644 docs/mcp.md "$pkgdir/usr/share/doc/splinterm/mcp.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/splinterm-mcp/LICENSE"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/splinterm-mcp/THIRD_PARTY.md"
}
