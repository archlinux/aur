#!/bin/sh
cd /opt/vodka || exit 1
exec ./vodka-launcher "$@"
