# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.342
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.342-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.342-x86_64")
sha512sums=('585f552b1ff033f834c318aad1ec4ebd82c6af4e700d9f3a6c0d9e414c431d7b509087cb320d7c39e52cccbd0140c0faadbf79c47bc18b229d4d241bac5fe409')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.342-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.342/agentboard-0.3.342-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
