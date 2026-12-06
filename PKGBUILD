# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=unreal-tournament-data-archiveorg
pkgver=436
pkgrel=6
pkgdesc='Unreal Tournament 99 (GOTY) data from the archive.org CD images'
arch=('any')
url='https://archive.org/details/ut-goty'
license=('LicenseRef-Proprietary')
makedepends=('libarchive')
optdepends=('unreal-tournament-bin: native binaries to play the game')
provides=('unreal-tournament-data')
conflicts=('unreal-tournament-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md"
        "UT_GOTY_CD1.iso::https://archive.org/download/ut-goty/UT_GOTY_CD1.iso"
        "UT_GOTY_CD2.iso::https://archive.org/download/ut-goty/UT_GOTY_CD2.iso"
        "OldUnreal-UTPatch469e-Linux-amd64.tar.bz2::https://github.com/OldUnreal/UnrealTournamentPatches/releases/download/v469e/OldUnreal-UTPatch469e-Linux-amd64.tar.bz2"
        "OldUnreal-UTPatch469e-Linux-arm64.tar.bz2::https://github.com/OldUnreal/UnrealTournamentPatches/releases/download/v469e/OldUnreal-UTPatch469e-Linux-arm64.tar.bz2")
noextract=("UT_GOTY_CD1.iso"
           "UT_GOTY_CD2.iso"
           "OldUnreal-UTPatch469e-Linux-amd64.tar.bz2"
           "OldUnreal-UTPatch469e-Linux-arm64.tar.bz2")
sha256sums=('dd29f0aa62954b8c9abf2ee5f52eae25933a50ba76b8bcc68980da1d84035501'
            'f1dc77670bf63342c58c99e3bc33c7042e0f94a2332059446f13a006de7b462b'
            'e184984ca88f001c5ddd52035d76cd64e266e26c74975161b5ed72366c74704f'
            'd95d8ee1cf95562ee023fd54035ec8813d4275f63d1847423220986edc8d00d8'
            '08c806aa3721b1970045aa158ad90051329d982e8a9a3661153900e9ccbf6b0c'
            '4c3978073b12b049c3ffdeb4d275cfc7a2313650f3eb5b94db06fbfee77c3e3b')

prepare() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh prepare
}

package() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh install "${pkgdir}"
}
