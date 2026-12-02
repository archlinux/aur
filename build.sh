#!/usr/bin/env bash

docker run \
    --rm \
    --platform linux/amd64 \
    -v "$(pwd)":/srv \
    --entrypoint /usr/bin/bash \
    --workdir /srv \
    docker.io/archlinux:latest -c '\
        pacman -Sy --noconfirm --needed archlinux-keyring && \
        pacman -Syu --noconfirm pacman-contrib pacman git sudo go fakeroot && \
        git config --global --add safe.directory /srv && \
        git clean -fdX && \
        uid=$(stat -c %u /srv) && \
        gid=$(stat -c %g /srv) && \
        groupadd -o -g "$gid" builder && \
        useradd -o -u "$uid" -g "$gid" -m builder && \
        sudo -u builder updpkgsums && \
        sudo -u builder bash -c "makepkg --printsrcinfo > .SRCINFO" && \
        sudo -u builder makepkg \
    '
