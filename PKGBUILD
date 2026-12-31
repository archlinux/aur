# Maintainer: James David Clarke <james@jamesdavidclarke.com>

pkgname=quark-ide-git
_pkgname=quark-ide
_gitname=Quark
pkgver=0.6.0.r0.g86c515f
pkgrel=1
pkgdesc='A batteries-included IDE written in Rust with Tauri, Leptos, and Tailwind CSS'
arch=('x86_64' 'aarch64')
url='https://github.com/JamesClarke7283/Quark'
license=('GPL-3.0-or-later' 'OFL-1.1' 'Apache-2.0' 'MIT')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'webkit2gtk-4.1'
)
makedepends=(
  'binaryen'
  'cargo'
  'git'
  'pkgconf'
  'rust-wasm'
  'tailwindcss'
  'trunk'
)
optdepends=(
  'bun: Running, testing, and debugging JavaScript and TypeScript'
  'claude-code: Working with Claude Code in the assistant (AUR)'
  'codelldb: Debugging Rust and native programs with CodeLLDB (AUR)'
  'delve: Debugging Go programs'
  'gdb: Debugging Rust and native programs'
  'git: Source control network operations, commits, and stashes'
  'go: Building, running, and testing Go projects'
  'gopls: Go language intelligence, linting, and formatting'
  'lldb: Debugging Rust and native programs with lldb-dap'
  'nodejs: Running, testing, and debugging JavaScript and TypeScript'
  'npm: Fetching the Claude Code, Codex and Pi adapters and MCP servers with npx'
  'oh-my-pi-bin: Working with Oh My Pi in the assistant (AUR)'
  'ollama: Running local AI models for the assistant'
  'openai-codex: Working with Codex in the assistant'
  'opencode: Working with OpenCode in the assistant'
  'pi-acp: Adapter for Pi, which npx fetches otherwise (AUR)'
  'pi-coding-agent: Working with Pi in the assistant (AUR)'
  'procps-ng: Ending everything a debugged program started'
  'pyright: Type-aware Python language intelligence (alternative to ty)'
  'python: Running and testing Python projects'
  'python-debugpy: Debugging programs that run on the system Python'
  'rust: Building, running, testing, and linting Rust projects'
  'rust-analyzer: Rust language intelligence'
  'rustup: Alternative to rust and rust-analyzer, with a choice of toolchains'
  'ty: Type-aware Python language intelligence'
  'typescript-language-server: Type-aware JavaScript and TypeScript language intelligence'
  'uv: Creating Python environments, adding packages, and running MCP servers with uvx'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto' '!debug')
source=(
  "$_gitname::git+$url.git"
  "$_pkgname.desktop"
)
sha256sums=(
  'SKIP'
  '42f6eefd866856da6f98803ca585daa4d87841c4354b5425edfcf90f6d1b21f4'
)

pkgver() {
  cd "$_gitname"
  (
    set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

prepare() {
  cd "$_gitname"
  unset RUSTUP_TOOLCHAIN
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  cargo fetch --locked --target wasm32-unknown-unknown
}

build() {
  cd "$_gitname"
  unset RUSTUP_TOOLCHAIN
  export CARGO_TARGET_DIR=target
  trunk build --release
  cargo build --release --frozen --package quark
}

package() {
  cd "$_gitname"

  install -Dm755 target/release/quark "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"

  # Application icons
  install -Dm644 src-ui/assets/quark.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  install -Dm644 src-tauri/icons/32x32.png \
    "$pkgdir/usr/share/icons/hicolor/32x32/apps/$_pkgname.png"
  install -Dm644 src-tauri/icons/128x128.png \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/$_pkgname.png"
  install -Dm644 src-tauri/icons/128x128@2x.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"
  install -Dm644 src-tauri/icons/icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"

  # License and third-party notices
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
  install -Dm644 COPYRIGHT.md "$pkgdir/usr/share/licenses/$pkgname/COPYRIGHT.md"
  install -Dm644 quark-ai/presets/README.md \
    "$pkgdir/usr/share/licenses/$pkgname/opencode-presets-NOTICE.md"
  install -Dm644 src-ui/assets/fonts/README.md \
    "$pkgdir/usr/share/licenses/$pkgname/fonts-NOTICE.md"
  find src-ui/assets/fonts -maxdepth 1 -type f -name '*.txt' -exec \
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" {} +
}
