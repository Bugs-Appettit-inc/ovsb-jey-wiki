# Fase 21 — LWJGL no guest: Mesa virgl e GL 4.0 no QEMU

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | smoke LWJGL com GL concluído no QEMU; menu Minecraft pendente |
| Data | 2026-12-15 |

## O que é

O degrau da Fase 20 saiu do host e entrou no sistema: **LWJGL 3.3.2 + HotSpot 27 + Mesa virgl no mesmo blob guest, com OpenGL 4.0 core provado no QEMU**. É a plataforma do Minecraft se encaixando — ainda não é o Minecraft, e GL aqui é virgl no QEMU (quem rasteriza é o host), não a GPU Intel HD 2500 do PC real.

## Prova

- **Kernel virgl, syscalls 54–62:** INFO/CAPS/CTX/RES/SUBMIT/TRANSFER/WAIT/PRESENT com validação ring 3, sem flag de teste. Clear magenta com readback de 786.432/786.432 pixels. Regressões de GPU, display e cubo verdes. Print `print-virgl-syscall.png` na galeria.
- **Mesa virgl executando no guest:** build guest enxuto (virgl+softpipe), winsys sobre as syscalls 54–62, EGL surfaceless sem `/dev/dri`. Clear + triângulo GLSL + readback provados, cerca de 106 fps em 64×64 no TCG/host — número de bancada pequena, não é FPS de jogo. Print `print-mesa-virgl.png` na galeria.
- **LWJGL no blob guest com GL:** blob padrão de 93,7 MB e blob Mesa GL de 116,7 MB, ambos com 0 símbolos indefinidos. Na serial do QEMU: `LWJGL SMOKE INICIO versao=3.3.2+13`, `LWJGL CORE OK / GLFW OK frames=52 teclas=2 chars=1 mouse=1`, `LWJGL OPENAL OK processados=2`, `LWJGL GL caps 33=true 40=true renderer=virgl version=4.0 Mesa 25.2.8`, readback centro `255,0,0` e canto `0,255,0`, `LWJGL GL OK (Mesa virgl/QEMU, nao e metal)` e `LWJGL SMOKE OK frames=56`. Print `print-lwjgl-gl-guest.png` na galeria: triângulo vermelho GLSL 330 sobre clear verde, present por cópia.
- **Entrada:** teclado, mouse e wheel PS/2 traduzidos para GLFW no guest, com dx/dy relativos de câmera provados no kernel. Scroll ainda não foi injetado no harness de teste.
- **Som:** OpenAL nulo com estado e streaming provados. Som real ainda é só desenho: syscalls 67–69 planejadas, caminho AC97 para HDA.
- **Persistência:** virtio-blk + JeyFS1 nas syscalls 63–66, save persiste entre boots. A JVM ainda não monta `/dados` e o JeyFS1 não sustenta o Minecraft.
- **Correção e otimização:** bug de `pthread attr` do substrato corrigido de verdade. Debate de otimização registrado: present flip-first, heap G1 de 1,5–2 GB, portões de medição e dissensos preservados.

## Limites

- GL é **virgl/QEMU**, não metal: HD 2500/crocus ainda não executou no PC real.
- Teto de **64 recursos virgl vivos** — o Minecraft estoura isso. Present ainda é por cópia; flip é o próximo degrau.
- **Regressão completa no mesmo boot não fechou:** smoke + JDistro juntos estouram a arena nativa de 495 MiB (`Chunk::new` malloc failed). Swing/Desktop fecham; o JDistro sobe, mas o `APP OK` não fechou com LWJGL no blob. Heap Java segue em Xmx64m.
- DNS falhando na regressão, causa ainda não investigada.
- Tempos do TCG não são FPS de jogo nem previsão do PC real.
- Minecraft **não foi baixado** e segue não prometido: só cópia legítima do Mateus quando a plataforma fechar.

## O que falta exatamente, em ordem

1. Arena maior + heap Java de 1,5–2 GB — resolve a regressão no mesmo boot e é pré-requisito do menu.
2. Teto de recursos virgl maior + present por flip, sem cópia.
3. `/dados` montado na JVM + JeyFS v2, com rename atômico e reclaim.
4. Som real provado e USB HID para teclado/mouse USB.
5. Mesa crocus executando no metal, na Intel HD 2500 (Gen7) do PC real.
6. Menu do Minecraft 1.20.4 com a cópia legítima do Mateus. Só depois, mundo singleplayer.

## Ver também

- [Índice das fases](README.md)
- [Fase 20 — LWJGL no host](fase-20.md)
- [Roadmap](../../ROADMAP.md)
