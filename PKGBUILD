# Maintainer: shyam (shyamganesh01@gmail.com)

_base=chisel
pkgname=chisel-jpillora
pkgver=v1.13.1
pkgrel=1
pkgdesc="Chisel is a fast TCP/UDP tunnel, transported over HTTP, secured via SSH. Single executable including both client and server."
arch=(any)
url="https://github.com/jpillora/chisel"
license=(MIT)
source=("README_${pkgver}.md::https://raw.githubusercontent.com/jpillora/chisel/$pkgver/README.md"
        "LICENSE_${pkgver}::https://raw.githubusercontent.com/jpillora/chisel/$pkgver/LICENSE")

makedepends=('github-cli' 'gzip')
sha512sums=('af7a2840c778f1de7c494a624451320599502fac6f45837d5af73e458ca63ff81f6f7de3c20a5f7abbcb9b2198c24c99204a96a038ba690ce3e0ff3a16d7dab2'
            '3578e4ff3bf6bf2cbe3f595ed648dadf6d82046b1b2ab53878aa9d67bc29a5ae9cd0713cc9291508f846f279418452d6cc88021e3bbe5e3f66949b07df6b507e')
conflicts=('chisel-tunnel' 'chisel-tunnel-bin')
provides=('chisel-jpillora')

pkgver() {
  gh release view -R jpillora/chisel --json tagName --jq '.tagName' -q '.[]' | sort -V | tail -n 1 | cut -d '-' -f 2 
}

prepare() {
  gh release download --pattern '*arm*' --pattern '*amd*' -R ${url} --clobber 
}

package() {

  # Install to /usr/share/chisel 
  find . -exec gzip {} \;
  ## Linux
  find . -name "*linux*" -printf "%f\n" -exec install -Dm644 {} "${pkgdir}/usr/share/${_base}/linux/{}" \;

  ## Windows
  find . -name "*windows*" -printf "%f\n" -exec install -Dm644 {} "${pkgdir}/usr/share/${_base}/windows/{}" \;
  
  ## MacOS
  find . -name "*darwin*" -printf "%f\n" -exec install -Dm644 {} "${pkgdir}/usr/share/${_base}/mac/{}" \;

  install -D -m644 "README_${pkgver}.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  
  install -Dm 644 LICENSE_${pkgver} -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

