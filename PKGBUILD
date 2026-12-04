# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.346
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.346-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.346-x86_64")
sha512sums=('64bb825c11b4e7f0b826e9d1ce95b5261edff32ec01d993ce8073c0ba1b46bdf8d25d0e6ca26c7f630d1f1d05dbcbb0afd0f5a1e25b2593495152006b887f3bb')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.346-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.346/agentboard-0.3.346-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
