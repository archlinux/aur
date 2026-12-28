# Maintainer: Joshua Williams <jjoshau@pm.me>
#
# Caldera ships its headless Plex player only as `curl .../install.sh | bash`,
# which unpacks into ~/caldera-music, copies a systemd user unit into
# ~/.config/systemd/user, and lets the daemon upgrade itself in place by
# running the bundled upgrade.sh. This package installs the same tarball under
# /usr/lib/caldera-music, keeping its bin/ lib/ share/ layout (the daemon finds
# the Plexamp web app relative to itself), and ships a user unit in the system
# location instead.
#
# Self-updating is left out: upgrade.sh is not installed, and it only ever
# targets ~/caldera-music anyway. Upgrades come from pacman.
#
# The daemon links the bundled ffmpeg 8 libraries (older sonames than Arch's
# ffmpeg) through a RUNPATH that points at the upstream build tree and ends in
# an empty entry, i.e. the current directory. It is rewritten to $ORIGIN/../lib.
#
# This tracks the beta channel, which like upstream's `install.sh --beta` means
# the newest build across the stable and beta lanes. caldera-music-bin tracks
# stable only.
#
# Upstream publishes no checksums, so the sums below are pinned from the
# downloaded tarballs.
#
# To bump:
#   curl -fsSL https://releases.caldera.homes/music/headless/latest/latest.json
#   curl -fsSL https://releases.caldera.homes/music/headless/beta/latest/latest.json
#   take whichever version is newer,
#   then set _upver, run updpkgsums, makepkg --printsrcinfo > .SRCINFO
#
pkgname=caldera-music-beta-bin
_upver=1.2.1
pkgver=${_upver//-/}
pkgver=${pkgver//beta./beta}
pkgrel=1
pkgdesc="Caldera Music headless Plex player daemon (beta channel, prebuilt)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://caldera.homes/music/headless/"
license=('LicenseRef-proprietary')
depends=('alsa-lib' 'glibc' 'libgcc' 'libstdc++' 'zlib')
makedepends=('patchelf')
optdepends=('curl: calderactl control script')
provides=('caldera-music')
conflicts=('caldera-music')
# The upstream binaries are already stripped; a debug package would be empty.
options=(!debug)
install="$pkgname.install"

_url="https://releases.caldera.homes/music/headless/v$_upver"
source=('caldera-music.service'
        'caldera-music.sh')
source_x86_64=("caldera-music-$_upver-x86_64.tar.gz::$_url/caldera-music-$_upver-linux-x86_64.tar.gz")
source_aarch64=("caldera-music-$_upver-aarch64.tar.gz::$_url/caldera-music-$_upver-linux-aarch64.tar.gz")
source_armv7h=("caldera-music-$_upver-armv7h.tar.gz::$_url/caldera-music-$_upver-linux-armv7.tar.gz")
# The tarball has no top-level directory, so unpack it into one in prepare().
noextract=("caldera-music-$_upver-x86_64.tar.gz"
           "caldera-music-$_upver-aarch64.tar.gz"
           "caldera-music-$_upver-armv7h.tar.gz")
sha256sums=('f7cfc22555d54cad4f907e2edc539266ee6a5916e48d3d169f015abe1415fc89'
            '912fb61bce6c0888bd5154c1e3fd12a141a7509f3e3c3b56f288bae6249ba922')
sha256sums_x86_64=('284e32c37bf557c5059b8e546c926eb5c3fc440a2b8e3e887c766896246c5f90')
sha256sums_aarch64=('bf8f75dadc8887a237c099e073213d3cf8edac63e8c6de2df7494edcb9f043fc')
sha256sums_armv7h=('99a8caf5e0eaa75139483d29b22a8b21b0b886b76cb6c3879eac9af90148f09a')

prepare() {
    rm -rf caldera-music
    mkdir caldera-music
    bsdtar -xf "caldera-music-$_upver-$CARCH.tar.gz" -C caldera-music
}

package() {
    local _src="$srcdir/caldera-music"
    local _dest="$pkgdir/usr/lib/caldera-music"

    install -dm755 "$_dest"
    cp -a "$_src/bin" "$_src/lib" "$_src/share" "$_dest/"
    local _elf
    for _elf in "$_dest"/bin/*; do
        patchelf --set-rpath '$ORIGIN/../lib' "$_elf"
    done
    for _elf in "$_dest"/lib/lib*.so.*; do
        [[ -L $_elf ]] || patchelf --set-rpath '$ORIGIN' "$_elf"
    done

    install -Dm755 "$srcdir/caldera-music.sh" "$pkgdir/usr/bin/caldera-music"
    install -Dm755 "$_src/calderactl" "$pkgdir/usr/bin/calderactl"
    install -Dm644 "$srcdir/caldera-music.service" \
        "$pkgdir/usr/lib/systemd/user/caldera-music.service"

    # Upstream ships no license text and publishes none, so record that by
    # reference.
    install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
    cat > "$pkgdir/usr/share/licenses/$pkgname/LICENSE" <<'EOF'
Caldera Music (headless) is proprietary software.

Caldera distributes the daemon without an accompanying license file and
publishes none alongside the release tarballs. See
https://caldera.homes/music/headless/

The bundled FFmpeg libraries and Plexamp web app are distributed by Caldera as
part of the same tarball and are installed here unmodified apart from RUNPATH.

This package only repackages the upstream build for pacman. It grants no
rights beyond those Caldera already provides.
EOF
}
