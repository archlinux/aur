#!/usr/bin/env bash
# Script to apply patch file (<build>.patch)

function report_status() {
    local name=$1
    local code=$2
    if [ $code -ne 0 ]; then
        echo "$name exited with non-zero status code $code" 1>&2
        exit 1
    fi
}

function find_patch_file() {
    local dir=$1
    local ret="$(find $dir -name '*.patch')"
    report_status "find" $?
    echo $ret
}

# Define the patch file, destination dir and delta temp dir
home="$(realpath "$(dirname "$0")")"
pf="$(find_patch_file $home)"
deltas="$(mktemp -d)"

# Iterate over entries in the TAR to generate a command array
echo "Generating command array"
readarray -t entries <<< $(cat $pf | gunzip -c - | tar -t)
commands=()
for entry in "${entries[@]}"; do
    if [ ! -z "${entry##*/}" ]; then
        if [[ $entry == xdelta/* ]]; then
            path=${entry:7}
            source="$home/$path"
            target="$home/$path"
            if [ ! -e "$source" ]; then
                source="/dev/null"
            fi
            delta="$deltas/$(basename "$path")"
            temp="$deltas/$(basename "$path").out"
            commands+=("cat \"$pf\" | gunzip -c - | tar -xOf - \"$entry\" > \"$delta\" && xdelta3 -d -s \"$source\" \"$delta\" \"$temp\" && mv -f \"$temp\" \"$target\" && echo \"- $path\"")
        elif [[ $entry == bsdiff/* ]]; then
            echo "bsdiff not implemented ($entry)" 1>&2
            exit 1
        else
            path=$entry
            target="$home/$path"
            commands+=("cat \"$pf\" | gunzip -c - | tar -xOf - \"$entry\" > \"$target\" && echo \"- $path\"")
        fi
    fi
done

# Execute the command array with nproc-aware parallelism
echo "Executing ${#commands[@]} commands"
pids=()
proc_count=0
proc_limit=$(nproc)
report_status "nproc" $?
for command in "${commands[@]}"; do
    bash -c "$command" & pids+=($!)
    proc_count=$((proc_count+1))
    if [ $proc_count -ge $proc_limit ]; then
        wait -n
        proc_count=$((proc_count-1))
    fi
done

# Join
result=0
for pid in "${pids[@]}"; do
    wait $pid
    ex=$?
    if [ ! "$ex" -eq 0 ]; then
        echo "Process $pid exited with status code $ex"
        result=1
    fi
done

# Cleanup
echo "Cleaning up"
rm -rf "$deltas"
exit $result

