# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.349
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.349-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.349-x86_64")
sha512sums=('2576b89489d6c6f30f659885a22b8ff8605cb94e1825768bb91fd1f8b993b0581623b766a13bf05f3ee5feea31cf417fc29e7d5322838f26989c5fde528afbbf')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.349-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.349/agentboard-0.3.349-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
