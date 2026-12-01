// SPDX-FileCopyrightText: 2026 OpenAI
// SPDX-License-Identifier: 0BSD

#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <webkit2/webkit2.h>

void webkit_settings_set_hardware_acceleration_policy(
    WebKitSettings *settings, WebKitHardwareAccelerationPolicy policy)
{
    __typeof__(&webkit_settings_set_hardware_acceleration_policy) set_policy =
        dlsym(RTLD_NEXT, "webkit_settings_set_hardware_acceleration_policy");
    if (!set_policy) {
        fprintf(stderr, "[acnext-login-render-fix] %s\n", dlerror());
        abort();
    }

    // The Casdoor dialog requests NEVER, which leaves its form unpainted.
    if (policy == WEBKIT_HARDWARE_ACCELERATION_POLICY_NEVER)
        policy = WEBKIT_HARDWARE_ACCELERATION_POLICY_ALWAYS;

    set_policy(settings, policy);
}
