# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=stable-diffusion.cpp-vulkan-bin
pkgver=master_1350_f8259ea
pkgrel=2
pkgdesc='stable-diffusion.cpp upstream Linux x86_64 prebuilt binaries with the Vulkan backend'
arch=('x86_64')
url='https://github.com/leejet/stable-diffusion.cpp'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'vulkan-icd-loader')
provides=('stable-diffusion.cpp')
conflicts=('stable-diffusion.cpp')
options=('!strip' '!debug')
_upstream_tag=master-1350-f8259ea
_commit=f8259ea
_ubuntu=24.04
source=("${pkgname}-${pkgver}.zip::https://github.com/leejet/stable-diffusion.cpp/releases/download/${_upstream_tag}/sd-master-${_commit}-bin-Linux-Ubuntu-${_ubuntu}-${CARCH}-vulkan.zip")
noextract=("${pkgname}-${pkgver}.zip")
sha256sums=('d0af70cf5fc3d8517d46b1d5b3bac4180535057c6c970992869e67f0f2c83a41')

prepare() {
    rm -rf "$srcdir/upstream"
    mkdir -p "$srcdir/upstream"
    bsdtar -xf "${pkgname}-${pkgver}.zip" -C "$srcdir/upstream"
}

package() {
    local upstream="$srcdir/upstream" executable license_file real base major
    test -x "$upstream/sd-cli"
    test -x "$upstream/sd-server"
    test -f "$upstream/libggml-vulkan.so"
    test -f "$upstream/stable-diffusion.cpp.txt"
    test -f "$upstream/ggml.txt"

    install -d "$pkgdir/usr/lib/$pkgname" "$pkgdir/usr/bin"
    install -m755 "$upstream/sd-cli" "$upstream/sd-server" "$pkgdir/usr/lib/$pkgname/"
    cp -a "$upstream"/lib*.so* "$pkgdir/usr/lib/$pkgname/"

    # Upstream's Vulkan ZIP flattens SONAME symlinks into duplicate files; restore symlinks.
    for real in "$pkgdir/usr/lib/$pkgname"/lib*.so.*.*; do
        [[ -f "$real" && ! -L "$real" ]] || continue
        real="${real##*/}"
        base="${real%%.so.*}.so"
        major="${real%.*.*}"
        [[ "$major" != "$real" ]] && ln -sf "$real" "$pkgdir/usr/lib/$pkgname/$major"
        ln -sf "${major:-$real}" "$pkgdir/usr/lib/$pkgname/$base"
    done

    for license_file in "$upstream"/*.txt; do
        [[ -f "$license_file" ]] || continue
        install -Dm644 "$license_file" "$pkgdir/usr/share/licenses/$pkgname/${license_file##*/}"
    done
    for executable in sd-cli sd-server; do
        ln -s "../lib/$pkgname/$executable" "$pkgdir/usr/bin/$executable"
    done
}
