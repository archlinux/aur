# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.340
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.340-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.340-x86_64")
sha512sums=('ec9750a5c774a34c16b8c08bcd9d33a2cc92fb632c7623038feb00f24e3f10559857dba7301175c1254bba95ebbbcb1a1d2f088ef2ad18b8ebef3da85f3163d7')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.340-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.340/agentboard-0.3.340-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
