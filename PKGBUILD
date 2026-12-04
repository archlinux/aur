# Maintainer: Eric Jingryd <tidynest@proton.me>
#
# Prebuilt Raven Nest MCP server, unpacked from the GitHub release. It installs
# the same files as raven-nest-mcp and skips the Rust build. Every scanner the
# server drives is an *optional* runtime dependency (see optdepends) - install
# only the ones you use. Many of those live in the BlackArch or AUR
# repositories rather than the official ones.
pkgname=raven-nest-mcp-bin
_name=raven-nest-mcp
pkgver=0.5.0
pkgrel=1
pkgdesc="MCP server exposing 22 security tools + Metasploit behind a safety-hardened interface (prebuilt)"
arch=('x86_64')
url="https://github.com/tidynest/raven-nest-mcp"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("$_name=$pkgver")
conflicts=("$_name")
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
_dir="raven-server-v$pkgver-$CARCH-unknown-linux-gnu"
source=("$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('e8c75a5be16c2e7d5d8183658de4d2830a2883739f0f53e4af3645a52594bd40')

package() {
  cd "$_dir"
  install -Dm755 "raven-server" "$pkgdir/usr/bin/raven-server"
  # Same paths as raven-nest-mcp, so the guides read the same for both.
  # Reference config - copy to your own config dir or point RAVEN_CONFIG at it.
  install -Dm644 "default.toml" "$pkgdir/usr/share/$_name/default.toml"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$_name/README.md"
  # Every guide, in a docs/ subfolder so the README's relative links resolve.
  local guide
  for guide in docs/*.md; do
    install -Dm644 "$guide" "$pkgdir/usr/share/doc/$_name/$guide"
  done
}
