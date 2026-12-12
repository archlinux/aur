// SPDX-License-Identifier: GPL-2.0-only
// CUPS entry point for Canon's PPD parser, PWG converter and IJ encoder.
#include <cups/cups.h>
#include <errno.h>
#include <limits.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

#include "common.h"
#include "paramlist.h"
#include "getsettings.h"

static volatile sig_atomic_t cancelled;
static volatile sig_atomic_t children[2];

static void cancel_job(int sig)
{
    int saved = errno;
    cancelled = 1;
    for (int i = 0; i < 2; i++)
        if (children[i] > 0)
            kill(children[i], sig);
    errno = saved;
}

/* Helpers are next to the filter in the build tree and in /usr/bin once installed. */
static void run_helper(char **args, int input, int output, int unused)
{
    char path[PATH_MAX];
    signal(SIGTERM, SIG_DFL);
    if (cancelled)
        _exit(1);
    close(unused);
    if (dup2(input, STDIN_FILENO) < 0 || dup2(output, STDOUT_FILENO) < 0) {
        perror("ERROR: Cannot connect Canon filters");
        _exit(1);
    }
    if (input != STDIN_FILENO)
        close(input);
    if (output != STDOUT_FILENO)
        close(output);

    const char *dir = GetExecProgPath();
    if (dir[0] == '/' && snprintf(path, sizeof(path), "%s%s", dir, args[0]) < (int)sizeof(path)) {
        execv(path, args);
        if (errno != ENOENT)
            goto failed;
    }
    snprintf(path, sizeof(path), "%s/%s", PROG_PATH, args[0]);
    execv(path, args);
failed:
    fprintf(stderr, "ERROR: Cannot execute %s: %s\n", args[0], strerror(errno));
    _exit(1);
}

static int convert(char **pwg, char **ij)
{
    int fds[2], running = 0, failed = 0;
    if (pipe(fds) < 0) {
        perror("ERROR: Cannot create Canon filter pipe");
        return 1;
    }

    for (int i = 0; i < 2 && !cancelled; i++) {
        pid_t pid = fork();
        if (pid < 0) {
            perror("ERROR: Cannot start Canon filter");
            failed = 1;
            break;
        }
        if (pid == 0) {
            if (i == 0)
                run_helper(pwg, STDIN_FILENO, fds[1], fds[0]);
            else
                run_helper(ij, fds[0], STDOUT_FILENO, fds[1]);
        }
        children[i] = pid;
        running++;
    }
    close(fds[0]);
    close(fds[1]);

    /* Reap whichever stage finishes first. Stop its peer on failure, even
       when it is blocked waiting for the next page from the scheduler. */
    while (running > 0) {
        if (failed || cancelled)
            cancel_job(SIGTERM);
        int status;
        pid_t pid = waitpid(-1, &status, 0);
        if (pid < 0) {
            if (errno == EINTR)
                continue;
            perror("ERROR: Cannot wait for Canon filters");
            return 1;
        }
        int i = pid == children[0] ? 0 : 1;
        children[i] = 0;
        running--;
        if (!WIFEXITED(status) || WEXITSTATUS(status) != 0) {
            if (!cancelled)
                fprintf(stderr, "ERROR: Canon filter %s failed\n", i ? ij[0] : pwg[0]);
            failed = 1;
        }
    }
    return failed || cancelled;
}

int main(int argc, char **argv)
{
    struct sigaction action = { .sa_handler = cancel_job };
    sigemptyset(&action.sa_mask);
    if (sigaction(SIGTERM, &action, NULL) < 0 || signal(SIGPIPE, SIG_IGN) == SIG_ERR)
        return 1;
    if ((argc != 6 && argc != 7) || !getenv("PPD") || strlen(argv[1]) > 36)
        return 1;
    if (argc == 7 && !freopen(argv[6], "rb", stdin)) {
        perror("ERROR: Cannot open CUPS raster file");
        return 1;
    }

    cups_option_t *options = NULL;
    int count = cupsParseOptions(argv[5], 0, &options);
    ParamList *settings = NULL, *area = NULL;
    int n, result = 1;
    if (count < 0 || strstr(argv[5], "PageSize=Custom") ||
        GetPrinterSettings(options, count, &settings, &n) != 0)
        goto invalid;

    char *size = ref_value_from_list(settings, "--papersize");
    char *media = ref_value_from_list(settings, "--media");
    char *gray = ref_value_from_list(settings, "--grayscale");
    char *duplex = ref_value_from_list(settings, "--duplex");
    char *dir = ref_value_from_list(settings, "--filterpath");
    if (!size || !media || !gray || !duplex || !dir ||
        GetPrinterableAreaOptionFromPPD(size, &area, &n) != 0)
        goto invalid;
    char *width = ref_value_from_list(area, "--printable_width");
    char *height = ref_value_from_list(area, "--printable_height");
    if (!width || !height || !atoi(width) || !atoi(height))
        goto invalid;

    const char *uuid = cupsGetOption("job-uuid", count, options);
    if (!uuid || strncmp(uuid, "urn:uuid:", 9) || strlen(uuid + 9) != 36)
        uuid = "";
    else
        uuid += 9;

    /* Upstream CUPS filters already expand copies on streamed input. */
    char *pwg[] = {"tocnpwg", "--printable_width", width, "--printable_height", height,
                   "--duplexprint", duplex, "--copies", argc == 7 ? argv[4] : "1", NULL};
    char *ij[] = {"tocanonij", "--uuid", (char *)uuid, "--jobid", argv[1],
                  "--duplexprint", duplex, "--grayscale", gray, "--mediatype", media,
                  "--papersize", size, "--filterpath", dir, NULL};
    result = convert(pwg, ij);
    goto done;
invalid:
    fputs("ERROR: Invalid Canon PPD or print settings\n", stderr);
done:
    param_list_free(area);
    param_list_free(settings);
    cupsFreeOptions(count, options);
    return result;
}
