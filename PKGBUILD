# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.341
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.341-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.341-x86_64")
sha512sums=('50a19d05c735238c4d0796be14fce6da4c362877c8b9ab4389099b57da42f8e7faa60b9e221b1a50958ba037c1a67b378d6fb4a76611c71c65227e182cf8be5c')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.341-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.341/agentboard-0.3.341-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
