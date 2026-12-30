# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Complete MOSS ecosystem meta-package for Arch Linux / CachyOS: pulls in the
# MahoragaOS node daemon, MOSS language compiler, Moss Roots multi-agent
# coordinator, MOSS-AI runtime + CLI control deck, native MOSS Workstation, and
# the MOSS WebAssembly cockpit.

pkgname=moss-suite
pkgver=1.1.0
pkgrel=1
pkgdesc="Complete MOSS ecosystem meta-package — MahoragaOS node, MOSS v0.8 language & verifier, Moss Roots, MOSS-AI runtime & CLI, MOSS Workstation, and Web Cockpit."
arch=('any')
url="https://gitlab.com/Bingusfan360"
license=('AGPL-3.0-or-later')
depends=(
  'moss'
  'moss-language'
  'moss-roots'
  'moss-ai'
  'moss-ai-cli'
  'moss-workstation'
  'moss-app'
)
optdepends=(
  'moss-term: native GPU/SDL terminal written in pure MOSS'
  'moth-terminal: lightweight native terminal emulator from Made With MOSS'
)

package() {
  install -d "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/README" <<'EOF'
moss-suite 1.1.0 installs the complete MOSS desktop and developer stack:
  - moss             MahoragaOS agentic node backend (v0.7.3+)
  - moss-language    MOSS v0.8 compiler, native ELF64/WASM emitters, public registry, and Living Law verifier
  - moss-roots       Multi-agent coordinator, QR pairing, and host standby/wake daemon (v0.2.0+)
  - moss-ai          Local MOSS-v5 neural engine and MOSS Studio GUI (v0.4.2+)
  - moss-ai-cli      Terminal TUI control deck and streaming chat client (v1.0.2+)
  - moss-workstation Native GTK/WebKit2GTK desktop hub and mcp-daemon QUIC/zstd tunnel (v0.3.0+)
  - moss-app         Browser-native Rust/Leptos WebAssembly protocol cockpit (v0.1.0+)
EOF
}
