# Fase 22 — Memória, dados, som e USB no QEMU

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | resto da plataforma provado no QEMU; PC real e menu Minecraft pendentes |
| Data | 2026-12-15 |

## O que é

Os degraus que faltavam depois da Fase 21 fecharam no QEMU: memória maior, virgl com flip, dados persistindo na JVM, som real no emulador, teclado/mouse USB e Mesa crocus preparada para o PC real. Ainda não é Minecraft nem prova no metal.

## Prova

- **Arena/heap:** arena nativa de 495 MiB para **3045 MiB**; G1 com `-Xms512m -Xmx2g`. Smoke LWJGL + JDistro no mesmo boot, sem `Chunk::new` falhando, com `APP OK`. Heap commitado chegou a cerca de 1496 MiB.
- **Virgl:** teto de 64 para **2048 recursos**, submit com 128 ids, flip e blit por GPU provados, `readbacks_delta=0`. O flip do app GL pelo winsys ainda não foi exercitado; o smoke usa FBO/readback.
- **`/dados` com JeyFS2:** 8192 entradas, rename atômico, reclaim, superbloco A/B e fsync real. A JVM escreveu no boot 1 e releu no boot 2: `JEY DADOS OK boot=2 anterior=1`.
- **Som no QEMU:** AC97 nas syscalls 67–69, PCM capturado em WAV e OpenAL ligado no mixer real, com fallback limpo sem device. HDA do PC real ainda falta.
- **USB HID:** teclado e mouse em boot protocol integrados, coexistindo com tether, com hotplug e regressões verdes no QEMU. Metal não provado.
- **Crocus preparado:** Mesa crocus-only guest compilou e linkou com 0 símbolos indefinidos, shim sobre syscalls 41–48 e fallback `SEM-GPU` honesto no QEMU.

## Limites

- GL segue **virgl/QEMU**, não metal: triângulo crocus na Intel HD 2500 real ainda não executou.
- Som HDA, disco USB/AHCI e HID no PC real ainda não foram provados.
- Heap com 1,5–2 GiB de objetos vivos ainda não foi provado; reserva e commit foram.
- No boot Mesa GL completo, smoke/JDistro fecharam, mas `APP OK` estourou 900 s em TCG.
- Minecraft **não foi baixado** e segue não prometido: só cópia legítima do Mateus.

## O que falta exatamente, em ordem

1. Triângulo crocus na HD 2500 real.
2. HDA, disco USB/AHCI e HID no PC real.
3. Menu do Minecraft 1.20.4 com cópia legítima.
4. Heap com 1,5–2 GiB de objetos vivos.
5. Boot Mesa GL completo dentro do timeout.

## Ver também

- [Índice das fases](README.md)
- [Fase 21 — LWJGL no guest](fase-21.md)
- [Roadmap](../../ROADMAP.md)
