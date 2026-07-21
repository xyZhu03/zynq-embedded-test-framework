#!/usr/bin/env python3
"""
Framework de test automatizado para plataforma Zynq (QEMU).
Arranca Linux embebido, ejecuta un binario de prueba y valida su salida.
"""

import pexpect
import sys
import time

IMAGES_DIR = "/home/xy/proyect_embedded_system/buildroot/output/images"
QEMU_CMD = (
    f"qemu-system-arm -M xilinx-zynq-a9 -m 1G "
    f"-display none -serial null -serial mon:stdio "
    f"-kernel {IMAGES_DIR}/uImage "
    f"-dtb {IMAGES_DIR}/zynq-zc702.dtb "
    f'-append "console=ttyPS0,115200 root=/dev/mmcblk0p2 rw rootwait" '
    f"-drive file={IMAGES_DIR}/sdcard.img,if=sd,format=raw"
)

def run_test(binary_name, expected_output, timeout=120):
    print(f"[TEST] Arrancando QEMU...")
    child = pexpect.spawn(QEMU_CMD, timeout=timeout, encoding="utf-8")
    child.logfile = sys.stdout  # muestra todo el output en vivo, útil para depurar

    try:
        print("[TEST] Esperando prompt de login...")
        child.expect("buildroot login:")
        child.sendline("root")

        print("[TEST] Esperando shell...")
        child.expect("# ")

        print(f"[TEST] Ejecutando /root/{binary_name}...")
        child.sendline(f"/root/{binary_name}")
        child.expect("# ")

        output = child.before

        print("\n[TEST] Validando salida...")
        if expected_output in output:
            print(f"[RESULTADO] PASS - se encontró: '{expected_output}'")
            result = True
        else:
            print(f"[RESULTADO] FAIL - no se encontró: '{expected_output}'")
            result = False

    except pexpect.TIMEOUT:
        print("[RESULTADO] FAIL - timeout esperando respuesta de QEMU")
        result = False
    except pexpect.EOF:
        print("[RESULTADO] FAIL - QEMU terminó inesperadamente")
        result = False
    finally:
        child.sendline("\x01x")  # Ctrl+A seguido de X, para cerrar QEMU limpio
        child.close(force=True)

    return result


if __name__ == "__main__":
    ok = run_test("hello_embedded", "Hola desde el ARM Cortex-A9 emulado!")
    sys.exit(0 if ok else 1)
