# Fase 15 — OpenJDK 27, link fechado e Hello ring 3

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

HotSpot 27 compilado, link sem indefinidos e Hello Java em ring 3 no QEMU. Correção: 27 não é LTS; LTS atual é 25 e próximo é 29.

## Prova

1121/1121 objetos, 0 símbolos indefinidos, HELLO JAVA ring3 e HELLO OK na serial.

## Limites

Na prova inicial era -Xint + SerialGC; app real ainda não provado.

## Próximos passos

JIT e G1.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
