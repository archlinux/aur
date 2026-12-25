_dotnet_ver=11.0
_commit=c726bb2345d2314dcea43ad48eb20a4826138faa # No tag, but a commit messages `⬆️ Bump version` only.

pkgname=sharpdbg
pkgver=0.1.22
pkgrel=1
pkgdesc="A .NET managed code debugger supporting the Debug Adapter Protocol."
arch=(x86_64)
url=https://github.com/MattParkerDev/sharpdbg
license=(MIT)
depends=(libgcc libstdc++ glibc "dotnet-runtime-${_dotnet_ver}")
makedepends=(git "dotnet-sdk-${_dotnet_ver}" "dotnet-targeting-pack-${_dotnet_ver}")
source=("git+https://github.com/MattParkerDev/sharpdbg.git#commit=${_commit}")
sha256sums=('64d94c021fdb4874163f88d226953e23e47c4a33d21c0f91158af47306e13858')

prepare() {
	dotnet --info | grep RID | cut -d : -f 2 | sed 's/arch/linux/' | xargs > _rid
	cd sharpdbg
    dotnet restore --runtime="$(< ../_rid)"
}

build() {
	cd sharpdbg
	dotnet publish --no-restore --configuration=Release \
		--runtime="$(< ../_rid)"
}

package() {
	cd sharpdbg
	mkdir -p "$pkgdir/usr/lib" "$pkgdir/usr/bin"
	cp -a --no-preserve=ownership "artifacts/publish/SharpDbg.Cli/release_$(< ../_rid)" "${pkgdir}/usr/lib/${pkgname}"
	ln -srfv "${pkgdir}/usr/lib/${pkgname}/SharpDbg.Cli" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 LICENSE.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
