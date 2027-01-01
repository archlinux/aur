# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Complete MOSS ecosystem meta-package for Arch Linux / CachyOS: pulls in the
# MahoragaOS node daemon, MOSS language compiler (v0.8.1+ S1==S2==S3), Moss Roots
# multi-agent coordinator, MOSS-AI Frontier v7.0 + MOSS Studio + moss-frontier,
# merged moss-ai TUI + moss-mini coding agent, native MOSS Workstation, and Web Cockpit.

pkgname=moss-suite
pkgver=1.3.0
pkgrel=1
pkgdesc="Complete MOSS ecosystem meta-package — MahoragaOS, MOSS v0.8.1+ compiler, Moss Roots, MOSS-AI Frontier v7.0 & Studio, moss-ai TUI & moss-mini, Workstation, and Web Cockpit."
arch=('any')
url="https://gitlab.com/Bingusfan360"
license=('AGPL-3.0-or-later')
depends=(
  'moss>=0.7.3'
  'moss-language>=0.8.1'
  'moss-roots>=0.2.0'
  'moss-ai>=0.6.0'
  'moss-ai-cli>=1.1.0'
  'moss-workstation>=0.3.0'
  'moss-app>=0.1.0'
)
optdepends=(
  'python-pyside6: MOSS Studio native desktop GUI (moss-desktop)'
  'python-rich: rich terminal UI for moss-ai, moss-mini, and moss-frontier'
  'python-sympy: SymPy Program-of-Thought math verification in Frontier v7.0'
  'bubblewrap: OS-level sandbox for moss-mini, Workspace Scratchpad, and Agent tools'
  'moss-term: native GPU/SDL terminal written in pure MOSS'
  'moth-terminal: lightweight native terminal emulator from Made With MOSS'
)

package() {
  install -d "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/README" <<'EOF'
moss-suite 1.3.0 installs the complete MOSS desktop, compiler, and Frontier AI stack:
  - moss             MahoragaOS agentic node backend (v0.7.3+)
  - moss-language    MOSS v0.8.1+ compiler (S1==S2==S3 algebraic/C99 2.24x speedup & Living-Law prover)
  - moss-roots       Multi-agent coordinator, QR pairing, and host standby/wake daemon (v0.2.0+)
  - moss-ai          MOSS-Frontier-v7.0 (94.2% GLM-5.4), moss-frontier CLI, Mission Control, & redesigned MOSS Studio GUI (v0.6.0+)
  - moss-ai-cli      Merged MOSS-AI control deck TUI (Frontier v7.0 + RSI) & moss-mini coding agent + rofi launchers (v1.1.0+)
  - moss-workstation Native GTK/WebKit2GTK desktop hub and mcp-daemon QUIC/zstd tunnel (v0.3.0+)
  - moss-app         Browser-native Rust/Leptos WebAssembly protocol cockpit (v0.1.0+)
EOF
}
