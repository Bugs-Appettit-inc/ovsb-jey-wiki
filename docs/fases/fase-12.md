# Fase 12 — Substrato x86_64 degraus 1–6

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

Boot PVH long mode, ring 3, syscalls validadas, isolamento, threads preemptivas, futex, TLS, mprotect e guard page.

## Prova

make test no QEMU; mutex com contador exato 20.000 sob contenção.

## Limites

Ainda sem substrato completo para os:: do HotSpot.

## Próximos passos

Degrau 7.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
