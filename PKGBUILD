# Maintainer: Phosphor Works Team <fuddlesworth at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2026 Phosphor Works Team
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Requires Plasma 6.7+ (KF6 6.26, Qt 6.11, KWin 6.7+). Builds against 6.7 and 6.8.

pkgname=plasmazones
# pkgver/pkgrel are placeholders; CI rewrites them against the release tag
# before publishing. See update-aur.sh in this directory.
pkgver=3.6.0
pkgrel=2
pkgdesc='Window snapping, tiling and scrolling for KDE Plasma'
arch=('x86_64')
url='https://github.com/phosphorworks/PlasmaZones'
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'BSL-1.0' 'BSD-3-Clause' 'CC0-1.0' 'HPND-sell-variant')

# KWin: minimum version, NOT an exact pin. The kwin-effect plugin's IID embeds
# KWin's exact upstream version string and KWin refuses to load an effect whose
# IID doesn't match its own version (even across patch bumps, e.g. 6.7.0 ->
# 6.7.1). An exact `kwin=<ver>` pin, however, makes pacman hold KWin back on
# -Syu whenever a newer KWin lands before this package is rebuilt, stranding the
# desktop in a half-upgraded Plasma ("No KScreen backend found", black screen).
# A mismatched effect is harmless — KWin reads the IID from plugin metadata and
# never loads a non-matching effect, so the .so stays inert; only the drag
# overlay is missing until a rebuild. Core tiling runs in the daemon +
# layer-shell QPA plugin and is independent of the effect.
depends=(
    'qt6-base'
    'qt6-declarative'
    'qt6-shadertools'
    'qt6-svg'
    'kconfig'
    'kconfigwidgets'
    'kirigami'
    'kcmutils'
    'kglobalaccel'
    'kcolorscheme'
    'qt6-wayland'
    'kwin>=6.7.0'
    # plasmazonesd draws its overlays through Vulkan only.
    'vulkan-icd-loader'
)
makedepends=(
    'cmake'
    'extra-cmake-modules'
    'ninja'
    'qt6-tools'
    'kwin'
    'wayland'
    'vulkan-headers'
    'vulkan-icd-loader'
)
optdepends=(
    'vulkan-driver: the Vulkan driver for the GPU, which plasmazonesd needs to draw'
    'plasma-activities: activity-based layouts'
    'hwdata: readable GPU names in the rendering device picker'
)
conflicts=('plasmazones-bin' 'plasmazones-git')
# The release tarball, then the archives the build compiles in: the
# phosphor-libs, phosphor-engine-libs and phosphor-components commits, the
# branding release and the shader packs commit that
# cmake/PlasmaZonesDependencies.cmake pins (version, URL and SHA-256), and the
# third-party sources that phosphor-libs commit pins in its own
# cmake/PhosphorDependencies.cmake. This file names none of them: the release
# workflow replaces each "pinned-archives" marker line with one entry for each
# archive, from the pin files of the tag that it publishes
# (tools/recipe-pins.py of the packaging repository). They stay archives
# (noextract): build() hands $srcdir to CMake as PHOSPHOR_DEPS_ARCHIVES, which
# checks each hash and unpacks it itself, so the build never reaches the
# network. The last two entries are the pacman hook and its script. They are
# files of this directory, because the release tarball of PlasmaZones does not
# contain them.
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    "phosphor-libs-00b17b576eea51b785d35376eae6d8cccca6e852.tar.gz::https://github.com/phosphorworks/phosphor-libs/archive/00b17b576eea51b785d35376eae6d8cccca6e852.tar.gz"
    "phosphor-engine-libs-5866eacb7feab893492f49d76b00af86fb0767f3.tar.gz::https://github.com/phosphorworks/phosphor-engine-libs/archive/5866eacb7feab893492f49d76b00af86fb0767f3.tar.gz"
    "phosphor-components-08ff5b8b44e584105c23347e1582f09a0b3f00f2.tar.gz::https://github.com/phosphorworks/phosphor-components/archive/08ff5b8b44e584105c23347e1582f09a0b3f00f2.tar.gz"
    "phosphor-branding-0.3.1.tar.gz::https://github.com/phosphorworks/branding/releases/download/v0.3.1/phosphor-branding-0.3.1.tar.gz"
    "phosphor-shader-packs-af9638df9dfcd0baf01a780b66fa25a85e90a5f4.tar.gz::https://github.com/phosphorworks/phosphor-shader-packs/archive/af9638df9dfcd0baf01a780b66fa25a85e90a5f4.tar.gz"
    "luau-0.745.tar.gz::https://github.com/luau-lang/luau/archive/refs/tags/0.745.tar.gz"
    "jsoncons-1.10.0.tar.gz::https://github.com/danielaparker/jsoncons/archive/refs/tags/v1.10.0.tar.gz"
    "kbuildsycoca.hook"
    "plasmazones-refresh-sycoca"
)
noextract=(
    'phosphor-libs-00b17b576eea51b785d35376eae6d8cccca6e852.tar.gz'
    'phosphor-engine-libs-5866eacb7feab893492f49d76b00af86fb0767f3.tar.gz'
    'phosphor-components-08ff5b8b44e584105c23347e1582f09a0b3f00f2.tar.gz'
    'phosphor-branding-0.3.1.tar.gz'
    'phosphor-shader-packs-af9638df9dfcd0baf01a780b66fa25a85e90a5f4.tar.gz'
    'luau-0.745.tar.gz'
    'jsoncons-1.10.0.tar.gz'
)
# The first entry is 'SKIP' so local `makepkg -p PKGBUILD` doesn't fail its
# integrity check on the placeholder pkgver. plasmazones-release.yml templates the
# real sha256 into that entry, and only that one, when publishing to AUR (see the
# awk rewrite in the publish-aur job, and update-aur.sh). Keep one entry per
# line with the release tarball's first: that rewrite relies on both.
sha256sums=(
    '32dc2efe090c09e30f9faf86940bfe48200170fa63ce4a520e178316917dbd32'
    '14ce6b73d00ee7ceb07f402198ecf58cd55d003b1070d664f88e22d650a2bca8' # phosphor-libs-00b17b576eea51b785d35376eae6d8cccca6e852.tar.gz
    '2549b3d84010189c9276bdf97310ea13bced0b65877bc512adf62d134863f339' # phosphor-engine-libs-5866eacb7feab893492f49d76b00af86fb0767f3.tar.gz
    '6db68f79b8dd7504b7406dcb1d7b84060f59ca1468e6ba56a10480c0172a3926' # phosphor-components-08ff5b8b44e584105c23347e1582f09a0b3f00f2.tar.gz
    'd6ec9261d4391148f5c21dfb02be410214d42ea675f1558a826042d63f495094' # phosphor-branding-0.3.1.tar.gz
    '6ad7adfc7aa8e93a4339c50f8259590cd9a3aac5d0ec91d146a269116f005cdc' # phosphor-shader-packs-af9638df9dfcd0baf01a780b66fa25a85e90a5f4.tar.gz
    '53c22773bace6cabbabaead576fbc08d11a0317fce11a3dbf9d027dda6849248' # luau-0.745.tar.gz
    'c829350a2eece662beb378143e2ab1c1cbb07d703687bf168626665a8a7d8bc1' # jsoncons-1.10.0.tar.gz
    'df64d66dffb8a711e4207cf0e297da3b6b586ddde10ab4f33dca00ede13fca0e' # kbuildsycoca.hook
    'd8066b6186c622bfc2e3f0ea59cc01a6c58869eab96219106a1b546b0664530e' # plasmazones-refresh-sycoca
)
install=plasmazones.install

build() {
    cmake -B build -S "PlasmaZones-$pkgver" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_TESTING=OFF \
        -DPHOSPHOR_DEPS_ARCHIVES="$srcdir" \
        -Wno-dev
    cmake --build build --parallel
}

package() {
    DESTDIR="$pkgdir" cmake --install build

    # Install pacman hook to auto-refresh sycoca cache
    install -Dm644 "$srcdir/kbuildsycoca.hook" \
        "$pkgdir/usr/share/libalpm/hooks/plasmazones-kbuildsycoca.hook"
    install -Dm755 "$srcdir/plasmazones-refresh-sycoca" \
        "$pkgdir/usr/share/libalpm/scripts/plasmazones-refresh-sycoca"

    # License files — GPL-3.0-or-later (main) + LGPL-2.1-or-later (the
    # bundled Phosphor component libraries). The `license=()` array
    # above declares both; both files must be shipped under
    # /usr/share/licenses.
    install -Dm644 "PlasmaZones-$pkgver/LICENSES/GPL-3.0-or-later.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "PlasmaZones-$pkgver/LICENSES/LGPL-2.1-or-later.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/COPYING.LESSER"

    # `cmake --install` above also installs PlasmaZones' private copy of
    # the Phosphor libraries and their layer-shell plugin in
    # /usr/lib/phosphor-works/plasmazones, and the notices of the code they
    # compile in, in /usr/share/licenses/plasmazones. It installs no headers,
    # CMake packages or files in Qt's directories.
}
