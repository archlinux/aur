# Maintainer: Tércio Martins <echo dGVyY2lvd2VuZGVsQGdtYWlsLmNvbQo= | base64 -d>
# Contributor: M.Reynolds <blackboxnetworkproject@gmail.com>

pkgname=pdf2epub
pkgver=1.1.0
pkgrel=1
pkgdesc="Convert PDF to EPUB and Markdown"
arch=('any')
url="https://github.com/overcuriousity/pdf2epub"
license=('MIT')
depends=('python-latex2mathml' 'python-markdown' 'python-marker-pdf' 'python-pytorch' 'python-transformers')
optdepends=('python-pytorch-cuda: GPU acceleration with Nvidia CUDA'
            'python-pytorch-rocm: GPU acceleration with AMD ROCm'
            'python-pytorch-xpu: GPU acceleration with Intel XPU')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('08f3a39798445cf85c7cccbfa233b94131fc7d3c34421c7fec7c749934d6d6915b7755a5779470c866bdd0389c392603c7eaf906b15085782281a84d10849989')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -d "$pkgdir/usr/lib/pdf2epub"

  install -Dm644 main.py \
                 "$pkgdir/usr/lib/pdf2epub/main.py"

  cp -dr --no-preserve=ownership modules \
        "$pkgdir/usr/lib/pdf2epub/"

  install -d "$pkgdir/usr/bin"

  cat > "$pkgdir/usr/bin/pdf2epub" <<'EOF'
#!/bin/sh
exec /usr/bin/python /usr/lib/pdf2epub/main.py "$@"
EOF

  chmod 755 "$pkgdir/usr/bin/pdf2epub"

  install -Dm644 "LICENSE" \
                  "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
