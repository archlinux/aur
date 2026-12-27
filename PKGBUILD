# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=unreal-tournament-bin
pkgver=469f
# Release candidate; the final 469f will be a pkgrel bump.
_preview=rc8
pkgrel=3
pkgdesc="Unreal Tournament 99 (GOTY) native binaries (OldUnreal)"
arch=('x86_64' 'aarch64')
url="https://github.com/OldUnreal/UnrealTournamentPatches"
license=('LicenseRef-OldUnreal')
depends=('unreal-tournament-data' 'sdl3' 'openal' 'libgl' 'glibc' 'hicolor-icon-theme')
# Upstream's aarch64 binaries link libgcc and libstdc++ dynamically; x86_64 links them statically.
depends_aarch64=('libgcc' 'libstdc++')
optdepends=('vulkan-icd-loader: Vulkan renderer')
provides=('unreal-tournament')
conflicts=('unreal-tournament' 'unreal-tournament-goty-steam')
replaces=('unreal-tournament-goty-steam')
options=('!strip' '!debug')
_patch=https://github.com/OldUnreal/UnrealTournamentPatches/releases/download/v${pkgver}-${_preview}/OldUnreal-UTPatch${pkgver}-Linux
source=("install.sh"
        "unreal-tournament.sh"
        "unreal-tournament.desktop"
        "unreal-tournament.png"
        "README.md")
# Renamed: every 469f release candidate uses the same file names.
source_x86_64=("${pkgname}-${pkgver}-${_preview}-amd64.tar.bz2::${_patch}-amd64.tar.bz2")
source_aarch64=("${pkgname}-${pkgver}-${_preview}-arm64.tar.bz2::${_patch}-arm64.tar.bz2")
sha256sums=('8ddb607ce12866f5f78fd7b3ba9dce8b389a7cee45ecdd2229d8c804752c3ea7'
            'a7902c95625712dde5525b548e9a4924edc2341784dc4368fcfe6bca41c62589'
            'ff7d19dd28cd8b956311a945aee2835174929d8bcd1c1ab88732a2908faccfcd'
            '69c9c5eb9ff8f6ee5cbfd9df5d16f68461d682fbb15c75a34627eaff2474190e'
            'a9f11de96fefd2ff49baf5c62ad221361e9c91870f719573e624be36fa9a307f')
sha256sums_x86_64=('cda1ad9ca5f619d3724ab2b00b82394b05e5cd9d14e64839a2d383cfe8874362')
sha256sums_aarch64=('d9e290246f371c2933ac05a245b735cd161c730ac68df773504fc94d8e479670')

package() {
    sh install.sh "${srcdir}" "${srcdir}" "${pkgdir}" "${CARCH}"
    install -Dm644 LICENSE.md -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
