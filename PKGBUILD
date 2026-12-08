# Maintainer: tee < teeaur at duck dot com >
# Co-maintainer: robertfoster
pkgname=rayfish-bin
# renovate: datasource=github-releases depName=rayfish/rayfish
pkgver=0.5.21
pkgrel=1
pkgdesc="P2P mesh VPN powered by iroh"
arch=(x86_64 aarch64)
url='https://rayfish.xyz'
license=(MPL-2.0)
provides=(rayfish)
conflicts=(rayfish)
source=("https://github.com/rayfish/rayfish/raw/v$pkgver/contrib/rayfish.service")
source_x86_64=("rayfish-x86_64-$pkgver.sha256::https://github.com/rayfish/rayfish/releases/download/v$pkgver/ray-linux-x86_64.sha256"
"rayfish-x86_64-$pkgver::https://github.com/rayfish/rayfish/releases/download/v$pkgver/ray-linux-x86_64")
source_aarch64=("rayfish-aarch64-$pkgver.sha256::https://github.com/rayfish/rayfish/releases/download/v$pkgver/ray-linux-aarch64.sha256"
"rayfish-aarch64-$pkgver::https://github.com/rayfish/rayfish/releases/download/v$pkgver/ray-linux-aarch64")
b2sums=('ea64e603735076c542af3d9c61520709df834f4255ee2da6bf05a66285a2b1bfdcd2f3a2c0ed98053f0f77f21b8df9fee116fc686778fc3f68e76d7e73f70737')
b2sums_x86_64=('a9346ee468d3a5d0eb1b0c53e08e0a461383fe8d3e1d5d01da5d9d8ef966e7867b5b348a88e0b90f53ef73445427d1d0b144fa01883f7d1f5ab97217d7eb487d'
               'dda42d270f737e0c5d50a85d04e225d62c94fabb39c5e83dbeeb57f3a7af5f9387db6f1537a232a171c86bbe1c7473346a2e23ce220751b6e2586eebe8b10b7b')
b2sums_aarch64=('678db1382cdda8c7da9fd0c36e0e66bdcce06ed3d6470eaffc4af2f979ac866552bd0f93fb925bea3a28ed227e20829e5d5179b814040b5e1dadec357629cbd1'
                'f45458ceeb4ef75e04f4e460148dae0316e6564c3873b384973bbb6b3c4a53f15445cca2a973eeff4db1ab1a040366019c867353b236001bab02963f2ecd8a70')

package() {
  install -Dm755 "rayfish-$CARCH-$pkgver" "$pkgdir/usr/bin/ray"
  sed -i "s|/local||" rayfish.service
  install -Dm644 rayfish.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions bash 2>/dev/null) "$pkgdir/usr/share/bash-completion/completions/ray"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions fish 2>/dev/null) "$pkgdir/usr/share/fish/vendor_completions.d/ray.fish"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions zsh  2>/dev/null) "$pkgdir/usr/share/zsh/site-functions/_ray"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions elvish 2>/dev/null) "$pkgdir/usr/share/elvish/lib/ray.elv"
}
