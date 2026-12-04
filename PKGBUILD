# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.348
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.348-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.348-x86_64")
sha512sums=('ac4489ba003c1cf8b0e3fd437f638aff227ba6588087282eae3478ec81a1eea09ba204533e59df5d5f917017ec99f0a430908484bf4eacc8a7aaad67ef17b9e7')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.348-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.348/agentboard-0.3.348-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
