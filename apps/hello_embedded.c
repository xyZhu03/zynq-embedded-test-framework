#include <stdio.h>
#include <unistd.h>

int main(void) {
    printf("Hola desde el ARM Cortex-A9 emulado!\n");
    printf("PID del proceso: %d\n", getpid());
    printf("Esto corre sobre Linux embebido en QEMU (Zynq).\n");
    return 0;
}
