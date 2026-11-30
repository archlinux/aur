# Maintainer: Connor Etherington <connor@agentics.co.za>
# ---
pkgname=agentics-agentboard
pkgver=0.3.339
pkgrel=1
pkgdesc="Agentics AgentBoard - the desktop PowerBoard host, an encrypted Agentics component decrypted and run at runtime by the Agentics launcher"
arch=('x86_64')
url="https://agentics.co.za"
license=('custom')
depends=('agentics')
options=('!strip' '!debug')
source=("agentics-agentboard-0.3.339-x86_64::https://repo.agentics.co.za/x86_64/agentics-agentboard-0.3.339-x86_64")
sha512sums=('bddd7e6938f6d4dec8fbe69057dfb7fd0c66c6bf297622ec161271d35941af1400c865e75fc18fe706cebc2bbe8711f4e3b5239607b4c462e6993583f3964041')

package() {
  install -Dm644 "$srcdir/agentics-agentboard-0.3.339-x86_64" "$pkgdir/opt/agentics/components/agentboard/0.3.339/agentboard-0.3.339-linux-amd64.enc"
  install -dm755 "$pkgdir/usr/share/doc/agentics-agentboard"
  printf '%s\n' \
    'agentics-agentboard ships the encrypted Agentics agentboard component.' \
    'It is decrypted and executed at runtime by the Agentics launcher (agentics)' \
    'and its managerd relay, which perform the sealed-box key exchange with the' \
    'Agentics hub. Install the agentics package and launch it to use this component.' \
    > "$pkgdir/usr/share/doc/agentics-agentboard/README"
}
