# Maintainer: tee < teeaur at duck dot com >
# Co-maintainer: robertfoster
pkgname=rayfish-bin
# renovate: datasource=github-releases depName=rayfish/rayfish
pkgver=0.5.25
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
b2sums_x86_64=('20c522fb54a795d12cc8c6b3e42b4e20bcc3894e9e36dfcbde45335e466c532d9004e9be4715c8423911b748264d2f18af4456de9b958b019072e19d54cd8487'
               '561ecf3f293f3bcaee5cfd5565099b78f1dce72f03216756304e8a183a83ab2413625a7daf535fb76aac80c2062af4410d9fbe79aa05bbc4c6b86d7e1434ecac')
b2sums_aarch64=('1eb04ad3c9ad9a3e0bf6566a7242a2cc30eb9ddcbe0b15525fb4a953406cc6a877e08f2b248f074a0f40b0ff3f2fcc19479ac1c25929c7e01465fbb989b578da'
                'b65b8ce7b32de35b92c12eee4f7e27a0421f66ac65a645e0e8582aada0cc50c9a7e2ec3fe6b6833c671017604a4cb3897039743e6cbcac919bf39d5583f262b4')

package() {
  install -Dm755 "rayfish-$CARCH-$pkgver" "$pkgdir/usr/bin/ray"
  sed -i "s|/local||" rayfish.service
  install -Dm644 rayfish.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions bash 2>/dev/null) "$pkgdir/usr/share/bash-completion/completions/ray"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions fish 2>/dev/null) "$pkgdir/usr/share/fish/vendor_completions.d/ray.fish"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions zsh  2>/dev/null) "$pkgdir/usr/share/zsh/site-functions/_ray"
  install -Dm644 <("$pkgdir/usr/bin/ray" completions elvish 2>/dev/null) "$pkgdir/usr/share/elvish/lib/ray.elv"
}
