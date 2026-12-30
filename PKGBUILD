# Maintainer: asyync1024 <asyync1024 at proton dot me>

_reponame=dxvk-sarek
pkgname=$_reponame-bin
pkgver=1.15.0
pkgrel=2
pkgdesc="Vulkan 1.1/1.2 based implementation of Direct3D 3/5/6/7/8/9/10/11 for Linux / Wine (binary)"
arch=('x86_64')
url="https://github.com/pythonlover02/$_reponame"
license=('Zlib')
source=("${url}/releases/download/v${pkgver}/${_reponame}-${pkgver}.tar.gz"
        "setup_dxvk_sarek.sh") # Many thanks to multiple dxvk AUR packages!
sha256sums=('fba453585fdd1bc14ad0670278857b87b1ab2a694f29ef17e08a9f9a4cc159cc'
            '33a0cd8d4881bba0f56fa6836d59be17f2099c2daec07053c4f49c000fbb19ab')
provides=($_reponame)
conflicts=($_reponame)

# TODO: Update package according to OpenGL implementation when released

package() {
    depends+=('bash' 'vulkan-driver' 'vulkan-icd-loader' 'which' 'wine>=7.1')
    optdepends+=('lib32-vulkan-icd-loader: 32-bit Windows application support')

    cd "$_reponame-$pkgver"
    _path="$pkgdir/usr/share/$pkgname"
    install -D build/x64/* -t "$_path/x64"
    install -D build/x32/* -t "$_path/x32"

    install -Dm755 "$srcdir/setup_dxvk_sarek.sh" -t "$pkgdir/usr/share/$pkgname/"
    install -d "$pkgdir/usr/bin"
    ln -s "/usr/share/$pkgname/setup_dxvk_sarek.sh" "$pkgdir/usr/bin/setup_dxvk_sarek"

    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
