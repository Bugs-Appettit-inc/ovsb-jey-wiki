# Fase 06 — Ring 3 i386

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

Kernel mínimo em ring 0; JVM, GL e app em ring 3, paginação, página 0 ausente e framebuffer só via syscall validada.

## Prova

App escreve em memória do kernel, recebe #PF, sistema relança e chega ao desktop.

## Limites

Um app por vez, sem NX nesta trilha e sem preempção por timer.

## Próximos passos

Dia a dia Java.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
