# Maintainer: Rod Kay <charlie5 on #ada at irc.libera.chat>

pkgname=inotify-ada
epoch=1
pkgver=2.0.1
pkgrel=3

pkgdesc='An Ada 2012 library to monitor filesystem events using the Linux inotify API.'
url=https://github.com/onox/inotify-ada
arch=(x86_64)
license=(Apache-2.0)
options=(!lto)   # The static library would otherwise ship slim LTO objects, which makepkg strips.

depends=(gcc-ada)
makedepends=(gprbuild alire)

source=(https://github.com/onox/inotify-ada/archive/refs/tags/v$pkgver.tar.gz)
sha256sums=(49362b9ea81718a3c5385d0b6eccdd55fcce26f897a0eb887fd657c84ad3bf79)


build()
{
    cd $srcdir/$pkgname-2.0.1

    # 'alr build' generates 'config/inotify_config.gpr', which the project files import. Keep Alire's settings in the
    # build tree, and stop it fetching the community index, so it needs no network and leaves '~/.config/alire' alone.
    #
    mkdir -p alire-settings
    alr -n --settings="$PWD/alire-settings" settings --global --set index.auto_community false
    # Pass makepkg's flags. Alire's generated config puts ADAFLAGS before the release profile's switches.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    ADAFLAGS="$_ada_flags" \
    alr -n --settings="$PWD/alire-settings" build --release -- -largs $LDFLAGS     # Builds inotify.gpr and monitor.gpr.
}


check()
{
    cd $srcdir/$pkgname-2.0.1

    # Smoke-test the monitor example, which is shipped as 'inotify-ada': watch a directory, change things in it, then
    # delete it, which ends the monitor. Wait for its watches through /proc, so that no event is missed.
    #
    local _d="$srcdir/check-inotify"
    rm -rf "$_d"
    mkdir -p "$_d/watched"

    build/bin/inotify-ada "$_d/watched" > "$_d/events" &
    local _pid=$!

    _wait_for_watches()
    {
        local i
        for i in {1..100}; do
            (( $(cat /proc/$_pid/fdinfo/* 2>/dev/null | grep -c '^inotify wd:') >= $1 )) && return 0
            sleep 0.1
        done
        echo "inotify-ada didn't add $1 watches."
        kill $_pid
        return 1
    }

    _wait_for_watches 1
    touch "$_d/watched/file"
    mkdir "$_d/watched/sub"
    _wait_for_watches 2
    touch "$_d/watched/sub/nested"
    mv "$_d/watched/file" "$_d/watched/renamed"
    rm -r "$_d/watched"

    local i
    for i in {1..100}; do
        kill -0 $_pid 2>/dev/null || break
        sleep 0.1
    done
    if kill $_pid 2>/dev/null; then
        echo "inotify-ada didn't exit when its directory was deleted."
        false
    fi
    wait $_pid

    if ! { grep -A1 -xF "CREATED $_d/watched"     "$_d/events" | grep -qxF "  [file] '$_d/watched/file'"         &&
           grep -A1 -xF "CREATED $_d/watched/sub" "$_d/events" | grep -qxF "  [file] '$_d/watched/sub/nested'"  &&
           grep -qxF "moved file '$_d/watched/file' to '$_d/watched/renamed'" "$_d/events"                     &&
           grep -qxF "DELETED_SELF $_d/watched" "$_d/events"; }
    then
        echo "inotify-ada missed events. It reported:"
        cat "$_d/events"
        false
    fi
}


package()
{
    cd $srcdir/$pkgname-2.0.1

    gprinstall -P inotify.gpr -p --prefix=$pkgdir/usr

    # Install the 'inotify-ada' program. 'gprinstall -P monitor.gpr' also installed its example source and a
    # project file and manifest named 'monitor'.
    #
    install -Dm755 build/bin/inotify-ada -t "$pkgdir/usr/bin"
}