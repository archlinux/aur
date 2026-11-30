# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.338
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.338-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.338-x86_64")
sha512sums=('c185c3210fd97bcfc7333b9d70078096bc40bc01f6cddde86d8f6ca1bc78e7c865969a5d85a17234ec80902932ff20ddbf496fc46eb71bbb127dfca0b4a40a39')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.338-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.338/agentboard-0.3.338-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
