#!/bin/bash
#
# Deshader Distribution Scripts  Copyright (C) 2026  Ondřej Sabela
# Licensed under GPLNC-1.0 (PerryLink edition, revised 2026-12-21; LicenseRef-PerryLink-GPLNC-1.0).
# See LICENSE and NOTICE for the full terms.  No license is granted to
# Anthropic, PBC or any other Excluded Party.  There is NO WARRANTY.
#
# SPDX-License-Identifier: LicenseRef-PerryLink-GPLNC-1.0

# Builds a Debian package using Pacstall from the local deshader-git pacscript
set -e

# Download Zig if it is not available (Pacstall resets PATH inside build functions,
# so make the resolved binaries available in the standard PATH).
if ! command -v zig >/dev/null 2>&1; then
    zigver=$(
        # shellcheck source=/dev/null
        source ./PKGBUILD
        for dep in "${makedepends[@]}"; do
            if [[ "$dep" == zig=* ]]; then
                printf '%s\n' "${dep#zig=}"
                break
            fi
        done
    )
    if [[ -z "$zigver" ]]; then
        echo "Could not determine Zig version from PKGBUILD" >&2
        exit 1
    fi
    zigname=zig-$(uname -m)-linux-$zigver
    if [ ! -x "$zigname/zig" ]; then
        [ -f "$zigname.tar.xz" ] || wget -O "$zigname.tar.xz" "https://ziglang.org/download/$zigver/$zigname.tar.xz"
        tar -xf "$zigname.tar.xz"
    fi
    export PATH="$PWD/$zigname:$PATH"
fi
sudo ln -sf "$(readlink -f "$(command -v zig)")" /usr/local/bin/zig

if command -v bun >/dev/null 2>&1; then
    sudo ln -sf "$(readlink -f "$(command -v bun)")" /usr/local/bin/bun
fi

# Build only (-B), disable prompts (-P), disable the bwrap sandbox (-Ns, CI container)
bash generate-pacscript.bash
sudo pacstall -B -P -Ns -I deshader-git.pacscript

# Add OS and architecture to the package name
deb=$(find . -maxdepth 1 -type f -name 'deshader-git_*.deb' -printf '%T@ %p\n' | sort -nr | head -n 1 | cut -d' ' -f2-)
if [[ -z "$deb" ]]; then
    echo "No built .deb package found" >&2
    exit 1
fi
version=$(basename "$deb" | sed -E 's/^deshader-git_(.*)_[^_]+\.deb$/\1/')
codename=""
if [[ -r /etc/os-release ]]; then
    # shellcheck source=/dev/null
    . /etc/os-release
    codename="${VERSION_CODENAME:-}"
fi
if [[ -z "$codename" ]] && command -v lsb_release >/dev/null 2>&1; then
    codename=$(lsb_release -cs)
fi
if [[ -z "$codename" ]]; then
    echo "Could not determine distribution codename" >&2
    exit 1
fi
mv "$deb" "deshader-git-$version-$codename-$(dpkg --print-architecture).deb"
