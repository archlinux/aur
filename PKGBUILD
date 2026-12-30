# Maintainer: asyync1024 <asyync1024 at proton dot me>

pkgname=dxvk-sarek
pkgver=1.15.0
pkgrel=2
pkgdesc="Vulkan 1.1/1.2 based implementation of Direct3D 3/5/6/7/8/9/10/11 for Linux / Wine"
arch=('x86_64')
url="https://github.com/pythonlover02/$pkgname"
license=('Zlib')
makedepends=('git' 'glslang' 'meson' 'mingw-w64-gcc')
source=("git+${url}.git#tag=v$pkgver"
        "git+https://github.com/KhronosGroup/Vulkan-Headers.git"
        "git+https://github.com/KhronosGroup/SPIRV-Headers.git"
        "setup_dxvk_sarek.sh") # Many thanks to multiple dxvk AUR packages!
sha256sums=('d8f19d576dbbaefec82e2a412fa60e1a60adff3f9482e6320b8f83b48acb73ce'
            'SKIP'
            'SKIP'
            '33a0cd8d4881bba0f56fa6836d59be17f2099c2daec07053c4f49c000fbb19ab')

# TODO: Update package according to OpenGL implementation when released

prepare() {
    cd "$pkgname"
    git submodule init
    git config --local submodule."include/vulkan".url "file://$srcdir/Vulkan-Headers"
    git config --local submodule."include/spirv".url "file://$srcdir/SPIRV-Headers"
    git -c protocol.file.allow=always submodule update
}

build() {
    cd "$pkgname"
    # mingw doesn't support ELF -z flags
    LDFLAGS="$(sed -E -e 's/\S*-z\S*//g' <<< "$LDFLAGS")"
    make
}

package() {
    depends+=('bash' 'vulkan-driver' 'vulkan-icd-loader' 'which' 'wine>=7.1')
    optdepends+=('lib32-vulkan-icd-loader: 32-bit Windows application support')

    cd "$pkgname"
    _path="$pkgdir/usr/share/$pkgname"
    install -D build/x64/* -t "$_path/x64"
    install -D build/x32/* -t "$_path/x32"

    install -Dm755 "$srcdir/setup_dxvk_sarek.sh" -t "$pkgdir/usr/share/$pkgname/"
    install -d "$pkgdir/usr/bin"
    ln -s "/usr/share/$pkgname/setup_dxvk_sarek.sh" "$pkgdir/usr/bin/setup_dxvk_sarek"

    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
