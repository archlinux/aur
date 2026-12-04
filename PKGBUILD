# Maintainer: Eric Jingryd <tidynest@proton.me>
#
# Source build of the Raven Nest MCP server. The server itself only needs glibc
# and libgcc (TLS is rustls, compiled in); every scanner it drives is an *optional* runtime
# dependency (see optdepends) - install only the ones you use. Many of those
# live in the BlackArch or AUR repositories rather than the official ones.
pkgname=raven-nest-mcp
pkgver=0.5.0
pkgrel=1
pkgdesc="MCP server exposing 22 security tools + Metasploit behind a safety-hardened interface"
arch=('x86_64')
url="https://github.com/tidynest/raven-nest-mcp"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
# makepkg's default `lto` adds -flto to CFLAGS, so the C half of aws-lc-sys
# (rustls's crypto backend) is built as GCC bitcode that the Rust linker
# cannot read, and the final link fails on undefined aws_lc_* symbols.
options=('!lto')
optdepends=(
  'nmap: port/service scanning and NSE'
  'masscan: high-rate port scanning'
  'whatweb: web technology fingerprinting'
  'httpx: HTTP probing and fingerprinting'
  'subfinder: passive subdomain enumeration'
  'dnsx: DNS toolkit'
  'dnsrecon: DNS enumeration'
  'katana: web crawling and endpoint discovery'
  'enum4linux-ng: SMB/AD enumeration'
  'netexec: credentialed AD/SMB enumeration (gated, off by default)'
  'nuclei: template-based vulnerability scanning'
  'nikto: web server scanning'
  'wpscan: WordPress scanning'
  'dalfox: XSS scanning'
  'feroxbuster: content discovery'
  'ffuf: web fuzzing'
  'sqlmap: SQL injection testing'
  'hydra: network login brute forcing'
  'john: password hash cracking'
  'gitleaks: secret scanning'
  'trufflehog: secret scanning with optional verification'
  'testssl.sh: TLS/SSL configuration testing'
  'metasploit: exploitation framework, powers the msf_* tools (off by default)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('399507604365efafc99b1003758c4b95ff1f8507320a95904efd2c0ceb014147')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin raven-server
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/raven-server" "$pkgdir/usr/bin/raven-server"
  # Reference config - copy to your own config dir or point RAVEN_CONFIG at it.
  install -Dm644 "config/default.toml" "$pkgdir/usr/share/$pkgname/default.toml"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  # Every guide, in a docs/ subfolder so the README's relative links resolve.
  local guide
  for guide in docs/*.md; do
    install -Dm644 "$guide" "$pkgdir/usr/share/doc/$pkgname/$guide"
  done
}
