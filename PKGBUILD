# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=opencl-vanity-gpg
pkgname=$_pkgname-bin
pkgver="1.0.2"
pkgrel="1"
pkgdesc="Rusty GPU/OpenCL-powered vanity PGP keys generator (Binary from GitHub release)"
arch=("x86_64")
depends=('ocl-icd')
optdepends=('opencl-driver: OpenCL implementation')

url="https://github.com/TransparentLC/opencl_vanity_gpg"
license=('AGPL-3.0')

source=(
"https://github.com/TransparentLC/opencl_vanity_gpg/releases/download/v$pkgver/opencl_vanity_gpg-x86_64-unknown-linux-gnu.zip"
"https://raw.githubusercontent.com/TransparentLC/opencl_vanity_gpg/refs/tags/v$pkgver/README.md"
"https://raw.githubusercontent.com/TransparentLC/opencl_vanity_gpg/refs/tags/v$pkgver/LICENSE"
)

sha256sums=('7e718942613b16697301e649678d28ab0e6a51e4eab8149de4921dbc0066c2c1'
            '0f32f60ab7fb1b05f1d00c4e8c71ca513c34cc6a5bb6b0dfebd17613d43fd2ff'
            '8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')

package() {
    install -Dm0755 "${srcdir}/opencl_vanity_gpg" "${pkgdir}/usr/bin/opencl_vanity_gpg"
    install -Dm0644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm0644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
