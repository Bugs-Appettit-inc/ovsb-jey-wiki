# Fase 20 — LWJGL 3.3.2: degrau no host (core, shim GLFW/OpenAL e Mesa)

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | degrau host concluído; guest pendente |
| Data | 2026-12-15 |

## O que é

Primeiro degrau do LWJGL, fechado **no host** — ainda não integrado ao blob nem rodando no guest do QEMU. Consenso registrado da equipe de otimização (`research/debate-consenso/lwjgl-2026-12-15.md`): ABI única LWJGL 3.3.2; primeiro Minecraft alvo 1.20.4 (LWJGL 3.3.2, Java 17, GL 3.2 core); alvo jogável 1.16.5 tentando LWJGL 3.3.2; nativos estáticos no blob, sem loader ELF dinâmico; GLFW vira shim próprio; OpenAL começa nulo com estado de verdade; Mesa virgl no QEMU e crocus no metal, mesmo contrato EGL surfaceless/FBO/present por cópia, com o backend sempre nomeado. Project Zomboid não é só LWJGL: FMOD, Assimp e RakNet vêm depois.

## Prova

- **Core LWJGL 3.3.2+13 no host (JDK 27):** alocador sistema sem jemalloc, MemoryStack aninhado, callback libffi chamado de C, exceção em callback propaga e o processo segue vivo, 10 mil ciclos conferidos. Inventário de 4.395 símbolos `Java_*`.
- **Shim GLFW + OpenAL nulo no host:** janela 1024×768, contexto, 120 swaps e callbacks de tecla, caractere, mouse, scroll e cursor. OpenAL nulo com device/contexto, fila de buffers, streaming, unqueue e estado stopped coerentes. Print `print-lwjgl-shim.png` na galeria da página principal — é o framebuffer software do shim no host, **não é OpenGL, Mesa nem guest**.
- **Mesa/GL no host:** build estático Mesa 25.2.8 fechou com virgl+softpipe+crocus, EGL surfaceless, sem LLVM/GLX/Vulkan. Clear verde + triângulo vermelho GLSL 330 + readback provados no host com backend **softpipe**, GL 3.3 core. Virgl e crocus compilaram e linkaram, mas ainda **não executaram**.
- **FPS medidos, cada um no seu lugar:** LWJGL+shim no host a 84,64 FPS (600 frames em 7,089 s, framebuffer software sem OpenGL); cubo virgl no QEMU a 8,07–8,20 FPS (encoder no kernel + llvmpipe no host — não é LWJGL e não prevê PC real). LWJGL no guest ainda não tem FPS, porque não está integrado ao blob.

## Limites

Nada disto rodou no guest: sem LWJGL no blob, sem present/input dos shims no sistema, sem virgl/crocus executando e sem Minecraft — que segue **não prometido**, só cópia legítima quando o degrau chegar. OpenAL é nulo (estado coerente, sem som). O print do shim é framebuffer software do host, não prova de GL.

## Próximos passos

Syscalls virgl 54–62 no kernel, winsys Mesa em ring 3, clear+readback no QEMU com backend virgl, JNI core do LWJGL pro guest, handles/classpath/launcher, present/input nos shims e smoke LWJGL próprio com GL. Só então o menu do Minecraft legítimo.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
