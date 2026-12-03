# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.345
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.345-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.345-x86_64")
sha512sums=('32a76d090bea84e046625d2431cf3b56a6ab754f362033a6413aae7152a79f2d98e6477f766fb42674a4b286a4e497175025fa8b54125288f38de956b0ef583f')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.345-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.345/agentboard-0.3.345-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
