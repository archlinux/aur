# Maintainer: Selene Bray-Hernandez <selebray1998@gmail.com>

# Binary repackage of Microsoft's official DirectX Shader Compiler (DXC) Linux
# redistributable tarball. Source: microsoft/DirectXShaderCompiler releases.
# Unofficial package: not affiliated with or endorsed by Microsoft. Provided
# as-is for convenience.
pkgname=dxc-bin
pkgver=1.10.2611
pkgrel=3
pkgdesc="Microsoft DirectX Shader Compiler (dxc/dxv) and DXIL libraries (binary redistributable)"
arch=('x86_64')
url="https://github.com/microsoft/DirectXShaderCompiler"
license=('NCSA' 'custom')
depends=('glibc' 'gcc-libs' 'zlib')
makedepends=('curl' 'python')
provides=('dxc' 'dxcompiler' 'dxil')
conflicts=('dxc' 'dxcompiler')
# Pre-built binary: nothing to compile, nothing to strip, no docs/man pages to
# compress. Keep the shipped ELF as-is (it carries its own $ORIGIN rpath).
options=('!strip' '!debug' '!libtool' '!staticlibs' '!zipman')

# The release asset name includes a build date (not derivable from the tag), so
# pkgver() resolves the latest tag and prepare() resolves the matching linux
# x86_64 asset + its sha256 digest via the GitHub API, then downloads and
# verifies it. No checksum sidecar is published; the digest comes from the
# release asset metadata.
source=()
sha256sums=()

pkgver() {
  local latest
  latest=$(curl -fsSL "https://api.github.com/repos/microsoft/DirectXShaderCompiler/releases/latest" 2>/dev/null \
    | python -c "import sys,json; print(json.load(sys.stdin)['tag_name'].lstrip('v'))" 2>/dev/null)
  printf '%s\n' "${latest:-$pkgver}"
}

prepare() {
  local tag="v${pkgver}"
  local api="https://api.github.com/repos/microsoft/DirectXShaderCompiler/releases/tags/${tag}"
  local meta url name digest
  meta=$(curl -fsSL "$api" | python -c "
import sys, json
for a in json.load(sys.stdin).get('assets', []):
    n = a['name']
    nl = n.lower()
    if nl.startswith('linux_dxc_') and ('x86_64' in nl or 'x64' in nl) and nl.endswith('.tar.gz'):
        d = a.get('digest') or ''
        print(a['browser_download_url'])
        print(n)
        print(d.replace('sha256:', ''))
        break
" 2>/dev/null) || return 1
  url=$(printf '%s\n' "$meta" | sed -n '1p')
  name=$(printf '%s\n' "$meta" | sed -n '2p')
  digest=$(printf '%s\n' "$meta" | sed -n '3p')
  if [ -z "$url" ] || [ -z "$name" ]; then
    echo "error: could not resolve linux x86_64 release asset for $tag" >&2
    return 1
  fi

  local dest="${SRCDEST:-$srcdir}/$name"
  if [ ! -f "$dest" ]; then
    curl -fL --retry 3 -o "$dest.part" "$url"
    mv "$dest.part" "$dest"
  fi

  if [ -z "$digest" ]; then
    echo "error: no sha256 digest in release metadata for $name" >&2
    return 1
  fi
  echo "$digest  $dest" | sha256sum -c -

  bsdtar -xf "$dest" -C "$srcdir"
}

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
