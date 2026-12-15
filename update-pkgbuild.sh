#!/usr/bin/env bash
# Check every _prams_ variant against the CEWE download server and update PKGBUILD.
# Usage: ./update-pkgbuild.sh [-w]   (without -w: dry run, only prints the diff)
set -euo pipefail
export LC_ALL=C.UTF-8   # iconv //TRANSLIT needs a UTF-8 locale, otherwise é -> ?

cd "$(dirname "$0")"
pkgbuild=PKGBUILD
host=https://dls.photoprintit.com
marker='AB HIER SOLLTE NICHTS MEHR GEAENDERT WERDEN'
write=0
[[ ${1-} == -w ]] && write=1
[[ -f $pkgbuild ]] || { echo "no $pkgbuild in $PWD" >&2; exit 1; }

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# Source only the data lines, never the whole PKGBUILD.
declare -A _scriptTailMd5sums
source <(grep -E '^_scriptTailMd5sums\[[0-9a-z.]+\]=("[0-9a-f]{32}( [0-9a-f]{32})*"|[0-9a-f]{32})$' "$pkgbuild")
source <(grep -E '^_prams_[A-Za-z]+=\(' "$pkgbuild")
default=$(grep -Po '^_productVariant=\K\w+' "$pkgbuild")
checksum_variant=$(grep -Po '^_checksumVariant=\K\w+' "$pkgbuild")
cur_src_sha=$(grep -Po "^sha256sums=\('\K[0-9a-f]{64}" "$pkgbuild")

[[ $default == "$checksum_variant" && -z ${_SETUP_FILE-} ]] \
	|| { echo "_productVariant is not the packaged default ($checksum_variant), refusing to run" >&2; exit 1; }

declare -A old_ver=() new_ver=() new_tail=()
errors=0
default_sha=

err() { echo "[ERROR] $*" >&2; errors=1; }
# Problems of non-default variants do not affect the published package, so they only warn.
problem() { if [[ $1 == "$default" ]]; then err "$1: ${*:2}"; else echo "[WARN]  $1: ${*:2}" >&2; fi; }
# Same extraction as pkgver() in the PKGBUILD.
field() { { grep -m1 -F "my \$$1" "$2" | grep -Po "'\K[^']*(?=')" | head -n1; } || true; }
# Same index logic as check() in the PKGBUILD.
tail_index() { local i=${1%.*}; [[ $i == 7.4 && ${1##*.} -gt 2 ]] && i=7.4a; echo "$i"; }

check_variant() {
	local var=$1 d=$tmp/$1
	local -n p=_prams_$var
	local loc=${p[0]} key=${p[1]} name=${p[2]} old=${p[3]}
	local file url ver tail idx known got want f head right mention

	# Same URL construction as the PKGBUILD.
	file=setup_$(echo "$name" | iconv -t ascii//TRANSLIT | sed 's/[ .]/_/g').tgz
	url=$host/download/Data/$key-$loc/hps/$file
	old_ver[$var]=$old
	mkdir -p "$d"

	if ! curl -fsSL --proto '=https' --tlsv1.2 --retry 3 --connect-timeout 20 -o "$d/setup.tgz" "$url"; then
		echo "[SKIP]  $var: download failed ($url)" >&2
		return
	fi
	if ! tar -xzf "$d/setup.tgz" -C "$d" install.pl 2>/dev/null || ! grep -q "$marker" "$d/install.pl"; then
		problem "$var" "no usable install.pl in $url"
		return
	fi

	for f in FULL_LOCALE:"$loc" KEYACCID:"$key" APPLICATION_NAME:"$name"; do
		got=$(field "${f%%:*}" "$d/install.pl")
		want=${f#*:}
		[[ $got == "$want" ]] || problem "$var" "${f%%:*} is '$got', PKGBUILD has '$want'"
	done

	# Mirror check(): the parameter section may only set the correct download server.
	head=$(sed "0,/$marker/p;d" "$d/install.pl")
	right=$(grep -Po '^my \$DOWNLOAD_SERVER\s+= "https://dls.photoprintit.com";' <<<"$head" || true)
	mention=$(grep -Po '.*\$DOWNLOAD_SERVER[^\r]*' <<<"$head" || true)
	[[ -n $right && $mention == "$right" ]] || problem "$var" "DOWNLOAD_SERVER handling changed, check() would fail"

	ver=$(field HPS_VER "$d/install.pl")
	[[ $ver =~ ^[0-9]+(\.[0-9]+)+$ ]] || { problem "$var" "cannot parse HPS_VER ('$ver')"; return; }

	tail=$(sed "0,/$marker/d" "$d/install.pl" | md5sum | cut -d' ' -f1)
	idx=$(tail_index "$ver")
	known=${_scriptTailMd5sums[$idx]-}
	if [[ -n $known ]]; then
		[[ " $known " == *" $tail "* ]] || problem "$var" "install.pl body for $idx changed (got $tail), check() fails; diff the body against a known one, then append the md5 to _scriptTailMd5sums[$idx]"
	elif [[ -n ${new_tail[$idx]-} && ${new_tail[$idx]} != "$tail" ]]; then
		err "$var: variants disagree on the tail md5 for new index $idx"
	else
		new_tail[$idx]=$tail
	fi

	[[ $var == "$default" ]] && default_sha=$(sha256sum "$d/setup.tgz" | cut -d' ' -f1)

	if [[ $ver == "$old" ]]; then
		echo "[OK]    $var $old"
	else
		echo "[NEW]   $var $old -> $ver"
		new_ver[$var]=$ver
	fi
}

for var in $(grep -Po '^_prams_\K[A-Za-z]+(?==\()' "$pkgbuild"); do
	check_variant "$var"
done

new=$tmp/PKGBUILD.new
cp "$pkgbuild" "$new"

# Replace only the version field (4th element) of each changed _prams_ line.
for var in "${!new_ver[@]}"; do
	sed -i -E "s/^(_prams_$var=\([a-z]{2}_[A-Z]{2} [0-9]+ '[^']*' )${old_ver[$var]//./\\.}([ )])/\1${new_ver[$var]}\2/" "$new"
	grep -q "^_prams_$var=(.* ${new_ver[$var]}[ )]" "$new" || err "$var: could not rewrite _prams_ line"
done

if (( ${#new_tail[@]} )); then
	for k in "${!new_tail[@]}"; do
		echo "_scriptTailMd5sums[$k]=${new_tail[$k]}"
	done | sort -V >"$tmp/tails"
	n=$(grep -n '^_scriptTailMd5sums\[' "$new" | tail -n1 | cut -d: -f1)
	sed -i "${n}r $tmp/tails" "$new"
fi

# pkgrel is decided against the published (committed) version, not the working copy.
published_ver=$(git show HEAD:"$pkgbuild" 2>/dev/null | grep -Po "^_prams_$default=\([^ ]+ [0-9]+ '[^']*' \K[0-9.]+" || true)
final_ver=${new_ver[$default]-${old_ver[$default]-}}
if [[ -n $published_ver && $final_ver != "$published_ver" ]]; then
	sed -i 's/^pkgrel=.*/pkgrel=1/' "$new"
elif [[ -n $default_sha && $default_sha != "$cur_src_sha" ]]; then
	echo "[WARN]  $default: setup file changed without a version change, bumping pkgrel" >&2
	rel=$(grep -Po '^pkgrel=\K[0-9]+' "$new")
	sed -i "s/^pkgrel=.*/pkgrel=$((rel + 1))/" "$new"
fi
if [[ -n $default_sha && $default_sha != "$cur_src_sha" ]]; then
	sed -i "s/^sha256sums=('$cur_src_sha'/sha256sums=('$default_sha'/" "$new"
fi

bash -n "$new" || err "rewritten PKGBUILD has syntax errors"

if cmp -s "$pkgbuild" "$new"; then
	echo "PKGBUILD is up to date."
	exit "$errors"
fi
diff -u "$pkgbuild" "$new" || true

if (( errors )); then
	echo "Errors above - not writing." >&2
	exit 1
fi
if (( write )); then
	command -v makepkg >/dev/null || { echo "makepkg not found, cannot regenerate .SRCINFO - not writing" >&2; exit 1; }
	cp "$new" "$pkgbuild"
	makepkg --printsrcinfo >"$tmp/SRCINFO" && cp "$tmp/SRCINFO" .SRCINFO
	echo "PKGBUILD and .SRCINFO updated. Review with: git --no-pager diff"
else
	echo "Dry run. Re-run with -w to apply."
fi
