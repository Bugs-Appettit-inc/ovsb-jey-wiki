# Fase 13 — Degrau 7: substrato para os::

| Campo | Valor |
|---|---|
| Projeto | OvsbOS-Jey |
| Status | concluída |
| Data | 2026-12-14 |

## O que é

Threads, mmap/munmap/mprotect, NX, relógio TSC, futex com timeout, sinais/safepoint, arquivos em memória, jimage sintético e loader ELF64 em ring 3.

## Prova

Marcadores DEGRAU7 OK, JEY64 OK e TESTE PASSOU x86_64 ring3.

## Limites

Sem PCI/ACPI/APIC/SMP completos; hardware real não provado.

## Próximos passos

Port/build HotSpot.

## Ver também

- [Índice das fases](README.md)
- [Roadmap](../../ROADMAP.md)
