# Fase 17 — JIT C1/C2 e G1

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

HotSpot 27 saiu de -Xint/SerialGC para tiered C1+C2 com G1 em ring 3, heap e code cache dimensionados para QEMU.

## Prova

Método quente tier 2→4, 13–15 pausas young do G1 por rodada e soma idêntica à do host em 2 rodadas.

## Limites

Carga sintética, não app de verdade; compact headers e AVX desligados.

## Próximos passos

App Java de verdade no HotSpot, classlib além de java.base e desktop no HotSpot.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
