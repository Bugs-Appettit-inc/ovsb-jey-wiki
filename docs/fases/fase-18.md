# Fase 18 — App Java de verdade e Thinlet no HotSpot

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

Jar multi-classe com lambda, stream, reflexão, arquivo, zip e virtual threads no HotSpot 27 ring 3, com JIT e G1. Thinlet original, verbatim e LGPL, dentro do desktop Looking Glass existente, sobre `java.awt` mínimo próprio carregado por fora do `java.base`.

## Prova

QEMU ring 3 verde, desktop em framebuffer de memória 640×480, flip frente/verso e ação do Thinlet por reflection. Checksums idênticos host × guest.

## Limites

Kernel x64 ainda sem tela nem entrada nesta fase, render em memória, ação sintética, sem cubo/dock GL e sem Swing de verdade ainda.

## Próximos passos

Swing/`java.desktop` de verdade, tela e entrada no kernel e desktop pronto.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
