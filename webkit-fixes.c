// Preloaded by the launcher to fix two problems in the app's WebKit use.
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdlib.h>
#include <string.h>
#include <webkit/webkit.h>

static const char *var = "WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS";

// The launcher lists this library first; preload only the rest into
// child processes
__attribute__((constructor)) static void init(void)
{
    const char *list = getenv("LD_PRELOAD");
    const char *rest = list ? strchr(list, ' ') : NULL;

    if (rest)
        setenv("LD_PRELOAD", rest + 1, 1);
    else
        unsetenv("LD_PRELOAD");
    unsetenv(var);
}

// The app turns the WebKit sandbox off; ignore that one call
gboolean g_setenv(const gchar *name, const gchar *value, gboolean overwrite)
{
    static gboolean (*real)(const gchar *, const gchar *, gboolean);

    if (strcmp(name, var) == 0)
        return TRUE;
    if (!real)
        real = (gboolean (*)(const gchar *, const gchar *, gboolean))
            dlsym(RTLD_NEXT, "g_setenv");
    return real(name, value, overwrite);
}

// The app's UI pages come without a content type, which newer WebKit
// does not show; guess the type from the file name
void webkit_uri_scheme_request_finish(WebKitURISchemeRequest *request,
                                      GInputStream *stream,
                                      gint64 length,
                                      const gchar *content_type)
{
    static __typeof__(&webkit_uri_scheme_request_finish) real;
    g_autofree gchar *guess = NULL;

    if (!real)
        real = (__typeof__(real))dlsym(RTLD_NEXT, "webkit_uri_scheme_request_finish");
    if (!content_type) {
        guess = g_content_type_guess(webkit_uri_scheme_request_get_path(request),
                                     NULL, 0, NULL);
        content_type = guess;
    }
    real(request, stream, length, content_type);
}
