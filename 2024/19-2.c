#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* gcc 19-2.c -g -o 19-2 */

char **towels = NULL;
int num_towels = 0;
char **designs = NULL;
int num_designs = 0;

long long all_possiblities(int d) {
    char *design = designs[d];
    int len = strlen(design);
    long long *possible = calloc(len + 1, sizeof(long long));
    possible[0] = 1;

    for (int i = 0; i < len; i++) {
        if (!possible[i]) continue;

        for (int t = 0; t < num_towels; t++) {
            int tlen = strlen(towels[t]);
            if (i + tlen <= len && strncmp(design + i, towels[t], tlen) == 0) {
                possible[i + tlen] += possible[i];
            }
        }
    }

    long long number = possible[len];
    free(possible);
    return number;
}

int main(void) {
    FILE *f = fopen("19.input", "r");
    char *line = NULL;
    size_t len = 0;
    int read;
    int p;
    int i;
    int x, y;
    while ((read = getline(&line, &len, f)) != -1) {
        if (strlen(line) < 1 || line[0] == '\n')
            continue;

            if (towels == NULL) {
            i = 0;
            line[strcspn(line, "\n")] = 0;
            char *token = strtok(line, ",");
            while (token != NULL) {
                if (towels == NULL)
                    towels = malloc(sizeof(char *) * (num_towels + 1));
                else
                    towels = realloc(towels, sizeof(char *) * (num_towels + 1));
                while (*token == ' ') token++;
                towels[num_towels++] = strdup(token);
                token = strtok(NULL, ",");
            }
        } else {
            if (designs == NULL)
               designs = malloc(sizeof(char *) * (num_designs + 1));
            else
                designs = realloc(designs, sizeof(char *) * (num_designs + 1));
            line[strcspn(line, "\n")] = 0;
            designs[num_designs++] = strdup(line);
        }
    }

    long long ret = 0;
    for (i = 0; i < num_designs; i++) {
        ret += all_possiblities(i);
    }
    printf("%lld\n", ret);
    fclose(f);
    free(line);
    return 0;
}
