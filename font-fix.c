// Preloaded into the benchmarks. Mandelbrot and N Body Gravity load a
// fixed Ubuntu font path; when it is missing, ask fontconfig instead.
#define _GNU_SOURCE
#include <dlfcn.h>
#include <string.h>
#include <unistd.h>
#include <fontconfig/fontconfig.h>
#include <ft2build.h>
#include FT_FREETYPE_H

static const char *ubuntu = "/usr/share/fonts/truetype/ubuntu/UbuntuMono-B.ttf";

FT_Error FT_New_Face(FT_Library library, const char *path, FT_Long index,
                     FT_Face *face)
{
    static __typeof__(&FT_New_Face) real;
    FcPattern *pat, *match;
    FcResult res;
    FcChar8 *file;
    int i;
    FT_Error err;

    if (!real)
        real = (__typeof__(real))dlsym(RTLD_NEXT, "FT_New_Face");
    if (!path || strcmp(path, ubuntu) != 0 || access(path, R_OK) == 0)
        return real(library, path, index, face);

    pat = FcNameParse((const FcChar8 *)"monospace:bold");
    FcConfigSubstitute(NULL, pat, FcMatchPattern);
    FcDefaultSubstitute(pat);
    match = FcFontMatch(NULL, pat, &res);
    FcPatternDestroy(pat);
    if (!match)
        return real(library, path, index, face);

    if (FcPatternGetString(match, FC_FILE, 0, &file) == FcResultMatch) {
        if (FcPatternGetInteger(match, FC_INDEX, 0, &i) == FcResultMatch)
            index = i;
        path = (const char *)file;
    }
    err = real(library, path, index, face);
    FcPatternDestroy(match);
    return err;
}
