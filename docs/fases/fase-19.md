# Fase 19 — JDistro sobre Swing, tela, mouse e teclado

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

JDistro 0.38 original (Korte, GPL-2.0 only, jar separado) sobre Swing de verdade headless no HotSpot ring 3. Kernel x64 com display Bochs VBE 1024×768 e entrada PS/2 traduzida para eventos AWT/Swing. Nada de UI inspirada.

## Prova

QEMU ring 3, `TESTE JDISTRO GUEST PASSOU`; janela arrastada pelo título, texto digitado via PS/2, Esc sai, regressão Swing/app intacta e blob de 88.543.264 B com 0 símbolos indefinidos. Print `jdistro-jey-qemu.png` na galeria da página principal. Startup guest de 42–50 s no TCG, paint de aproximadamente 1,0–2,3 s e present de aproximadamente 31–33 ms.

AoTOC/Leyden: AOTCache no host reduziu o startup de 3,87 s para 3,09 s, cerca de 20%, com cache de 27,6 MiB. No guest ainda não cabe: a identidade do HotSpot difere, falta fork/exec no substrato e mais 28 MiB estouram arena/G1 atuais.

## Limites

Sem peer de janela completo, foco manual, resize pela borda não feito, present de frame inteiro, BuExplorer em "Reading..." no guest, apps via KFrame/LAoS/applet não exercitados, resolução fixa 1024×768, PS/2 layout US e hardware real não provado.

## Próximos passos

Dirty-rect no present, BuExplorer listando no guest, resize/foco, rede, som, GL de verdade e, bem depois, Minecraft.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
