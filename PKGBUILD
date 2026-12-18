# Maintainer: Selene Bray-Hernandez <selebray1998@gmail.com>

# Binary repackage of Microsoft's official DirectX Shader Compiler (DXC) Linux
# redistributable tarball. Source: microsoft/DirectXShaderCompiler releases.
pkgname=dxc-bin
pkgver=1.10.2611
pkgrel=1
pkgdesc="Microsoft DirectX Shader Compiler (dxc/dxv) and DXIL libraries (binary redistributable)"
arch=('x86_64')
url="https://github.com/microsoft/DirectXShaderCompiler"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'zlib')
provides=('dxc' 'dxcompiler' 'dxil')
conflicts=('dxc' 'dxcompiler')
# Pre-built binary: nothing to compile, nothing to strip, no docs/man pages to
# compress. Keep the shipped ELF as-is (it carries its own $ORIGIN rpath).
options=('!strip' '!debug' '!libtool' '!staticlibs' '!zipman')

_source="linux_dxc_2026_11_25.x86_x64.tar.gz"
source=("$pkgname-$pkgver.tar.gz::https://github.com/microsoft/DirectXShaderCompiler/releases/download/v$pkgver/$_source")
sha256sums=('71ee050836a94a9086dd8dfae37c7aa82e7bec55743f4601c3c38d6fb648f005')

# No checksum sidecar is published for this release, so the sum is the hash of
# the verified download. Refresh pkgrel + sha256sum together if Microsoft
# re-pushes the artifact under the same version.

package() {
    # bin/ -> /usr/bin, lib/ -> /usr/lib, include/ -> /usr/include
    install -dm755 "$pkgdir/usr/bin" "$pkgdir/usr/lib" "$pkgdir/usr/include"

    install -m755 bin/dxc bin/dxv bin/dxv-3.7 "$pkgdir/usr/bin/"
    install -m755 lib/libdxcompiler.so lib/libdxil.so "$pkgdir/usr/lib/"

    # Headers
    cp -a include/dxc "$pkgdir/usr/include/dxc"
    cp -a include/hlsl "$pkgdir/usr/include/hlsl"

    # Licenses
    install -Dm644 LICENSE-MS.txt  "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MS.txt"
    install -Dm644 LICENSE-LLVM.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE-LLVM.txt"

    # Release notes as documentation
    install -Dm644 ReleaseNotes.md "$pkgdir/usr/share/doc/$pkgname/ReleaseNotes.md"
}
