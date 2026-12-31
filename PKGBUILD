# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of aurgen and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=aurgen
pkgver=2.0.1
pkgrel=1
pkgdesc='Generate, test and publish AUR packages for GitHub projects'
arch=('any')
url='https://github.com/eserlxl/aurgen'
license=('GPL-3.0-or-later')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('curl' 'jq' 'util-linux' 'bash' 'coreutils' 'diffutils' 'findutils' 'gawk' 'git' 'gnupg' 'grep' 'gzip' 'openssh' 'pacman' 'pacman-contrib' 'perl' 'sed' 'tar')
optdepends=('github-cli: create GitHub releases and upload assets in aur mode' 'shellcheck: lint mode' 'namcap: PKGBUILD checks in test mode' 'bubblewrap: PKGBUILD import and sandboxed make install for runtime dependency detection')
source=("https://github.com/eserlxl/aurgen/releases/download/v2.0.1/aurgen-2.0.1.tar.gz" "https://github.com/eserlxl/aurgen/releases/download/v2.0.1/aurgen-2.0.1.tar.gz.sig")
b2sums=('4b99333304b448392175150a4f39f503f24315a58d33399c81922faccc762bc563048f5ce6c298d7918a20c43f66cf7274f74b1229aeac0da15bd98cb168f54b'
        'SKIP')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    # No build steps required
    :
}

# Helper function to copy and rebase paths with optional exclusions
copy_tree() {
    local src="$1" destbase="$2" mode="$3"
    shift 3
    [[ -d "$src" ]] || return 0

    # Each `wait` ends the helper before the next file test: when both ask fakeroot at once, it prints
    # "libfakeroot internal error".
    local rel_src
    # realpath prints an absolute path for a source outside --relative-base.
    IFS= read -r -d '' rel_src < <(realpath -ez --relative-base="$project_root" -- "$src") || return 1
    wait "$!" 2>/dev/null || :
    if [[ "$rel_src" == /* ]]; then
        printf 'Copy source %s resolves outside the project to %s\n' "$src" "$rel_src" >&2
        return 1
    fi
    local abs_src="$project_root"
    if [[ "$rel_src" != . ]]; then
        abs_src="${project_root%/}/$rel_src"
    fi

    if [[ -z "${pkgdir:-}" ]]; then
        printf 'pkgdir is unset\n' >&2
        return 1
    fi
    if [[ ! -e "$pkgdir" && ! -L "$pkgdir" ]]; then
        mkdir -p -- "$pkgdir" || return 1
    fi
    local pkg_root
    IFS= read -r -d '' pkg_root < <(realpath -ez -- "$pkgdir") || return 1
    wait "$!" 2>/dev/null || :
    if [[ ! -d "$pkg_root" ]]; then
        printf 'Package root %s is not a directory\n' "$pkgdir" >&2
        return 1
    fi

    # Patterns stay find arguments so install-YAML metacharacters are not executed.
    local -a find_cmd=(find "$abs_src" \( -type f -o -type l \))
    local exclude
    for exclude in "$@"; do
        # Trim whitespace
        exclude="${exclude#"${exclude%%[! ]*}"}"
        exclude="${exclude%"${exclude##*[! ]}"}"
        if [[ -n "$exclude" ]]; then
            find_cmd+=(-not -path "$abs_src/$exclude/*")
        fi
    done
    find_cmd+=(-print0)

    local -a files=()
    mapfile -d '' -t files < <("${find_cmd[@]}") || return 0
    wait "$!" 2>/dev/null || :

    local file relpath rest part cur dest link_target file_mode i last
    local -a parts=()
    for file in "${files[@]}"; do
        # find starts at $abs_src, so every name begins with it.
        relpath="${file#"${abs_src%/}/"}"
        # An executable rule installs programs, not the notes and leftovers beside them. Files in
        # a subdirectory are data that a program can need.
        if (( 8#$mode & 8#111 )); then
            case "$relpath" in
                .*) continue ;;
                */*) ;;
                README|README.*|*.md|*~|*.bak|*.orig|*.sw[op]) continue ;;
            esac
        fi
        rest="$destbase/$relpath"
        parts=()
        while [[ -n "$rest" ]]; do
            if [[ "$rest" == */* ]]; then
                part="${rest%%/*}"
                rest="${rest#*/}"
            else
                part="$rest"
                rest=""
            fi
            case "$part" in
                ''|.) continue ;;
                ..)
                    printf 'Copy destination %s/%s escapes pkgdir\n' "$destbase" "$relpath" >&2
                    return 1
                    ;;
            esac
            parts+=("$part")
        done
        if (( ${#parts[@]} == 0 )); then
            printf 'Copy destination %s/%s resolves to pkgdir\n' "$destbase" "$relpath" >&2
            return 1
        fi
        cur="$pkg_root"
        last=$(( ${#parts[@]} - 1 ))
        for (( i = 0; i < last; i++ )); do
            cur="${cur%/}/${parts[i]}"
            if [[ -L "$cur" ]]; then
                printf 'Copy destination %s/%s traverses symlink %s\n' "$destbase" "$relpath" "$cur" >&2
                return 1
            fi
            if [[ -e "$cur" ]]; then
                if [[ ! -d "$cur" ]]; then
                    printf 'Copy destination %s/%s has non-directory parent %s\n' "$destbase" "$relpath" "$cur" >&2
                    return 1
                fi
            else
                mkdir -m755 -- "$cur" || return 1
            fi
        done
        # Git keeps no empty directory, so a placeholder stands for its directory.
        [[ "${parts[last]}" != .gitkeep && "${parts[last]}" != .keep ]] || continue
        dest="${cur%/}/${parts[last]}"
        if [[ -L "$dest" || -d "$dest" ]]; then
            printf 'Copy destination %s/%s targets existing symlink or directory %s\n' "$destbase" "$relpath" "$dest" >&2
            return 1
        fi
        if [[ -L "$file" ]]; then
            IFS= read -r -d '' link_target < <(readlink -z -- "$file") || return 1
            wait "$!" 2>/dev/null || :
            ln -sT -- "$link_target" "$dest" || return 1
        else
            # A read-only rule leaves a helper program executable.
            file_mode="$mode"
            [[ "$mode" != 644 || ! -x "$file" ]] || file_mode=755
            install -m"$file_mode" -T -- "$file" "$dest" || return 1
        fi
    done
}

package() {
    [[ -n "${srcdir:-}" ]] || return 1
    cd "$srcdir/$pkgname-$pkgver" || return 1
    local project_root src_root
    IFS= read -r -d '' project_root < <(realpath -ez .) || return 1
    wait "$!" 2>/dev/null || :
    IFS= read -r -d '' src_root < <(realpath -ez -- "$srcdir") || return 1
    wait "$!" 2>/dev/null || :
    if [[ "$project_root" != "$src_root" && "$project_root" != "${src_root%/}/"* ]]; then
        printf 'Source root %s resolves outside srcdir %s\n' "$project_root" "$src_root" >&2
        return 1
    fi
    # Install license file
    for name in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING COPYING.md; do
        if [[ -f "$name" ]]; then
            install -Dm644 "$name" "$pkgdir/usr/share/licenses/$pkgname/LICENSE" || return 1
            break
        fi
    done

    # Copy sections based on configuration
    local copy_status
    copy_tree "bin" "usr/bin" "755"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "lib" "usr/lib/aurgen" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "doc" "usr/share/doc/aurgen" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "etc" "etc/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "share" "usr/share/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "include" "usr/include/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "local" "usr/local/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "var" "var/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    copy_tree "opt" "opt/$pkgname" "644"
    copy_status=$?
    (( copy_status == 0 )) || return "$copy_status"
    echo "$pkgver" > "$pkgdir/usr/lib/aurgen/VERSION"
    local _aurgen_post_status=$?
    (( _aurgen_post_status == 0 )) || return "$_aurgen_post_status"
    local _aurgen_pkg_root="" _aurgen_staged="" _aurgen_rel="" _aurgen_has_payload=0
    local _aurgen_license_dir="usr/share/licenses${pkgname:+/$pkgname}"
    if [[ -n "${pkgdir:-}" && -d "$pkgdir" ]]; then
        IFS= read -r -d '' _aurgen_pkg_root < <(realpath -ez -- "$pkgdir") || return 1
        wait "$!" 2>/dev/null || :
        while IFS= read -r -d '' _aurgen_staged; do
            if (( ! _aurgen_has_payload )); then
                _aurgen_rel="${_aurgen_staged#"${_aurgen_pkg_root%/}/"}"
                if [[ "$_aurgen_rel" != "$_aurgen_license_dir" && "$_aurgen_rel" != "${_aurgen_license_dir}/"* ]]; then
                    _aurgen_has_payload=1
                fi
            fi
        done < <(find "$_aurgen_pkg_root" \( -type f -o -type l \) -print0)
    fi
    if (( ! _aurgen_has_payload )); then
        echo 'No package payload was installed outside usr/share/licenses/. Check the copy rule sources (bin lib doc etc share include local var opt) or package.post_package in aurgen.install.yaml.' >&2
        return 1
    fi
}
