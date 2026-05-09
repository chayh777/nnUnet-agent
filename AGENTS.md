# AGENTS.md

## Project

This is a research + prototype + skill productization monorepo for evaluating LLM agents as nnU-Net experiment planners.

It is not a pure Skill repository.

The goal is to compare Agent-generated experiment plans with nnU-Net default plans, then decide whether the final Skill should be replacement-based, parallel-planning-based, or assistant/critic-based.

## Core Principles

Follow four rules:

1. **Think before coding**  
   Understand the request, identify the affected layer, and avoid guessing nnU-Net behavior.

2. **Simplicity first**  
   Implement the smallest useful version. Do not build frameworks, schedulers, or AutoML infrastructure before dry-run comparison works.

3. **Surgical changes**  
   Touch only files relevant to the task. Do not refactor unrelated code.

4. **Goal-driven execution**  
   Every change should have a clear verification path: unit test, fixture dry-run, integration test, or smoke run.

## Repository Layout

Use these locations:

```text
docs/        project design, execution chain, research protocol
src/         deterministic tools and experiment code
skills/      final Skill-facing files only
knowledge/   nnU-Net planning knowledge
prompts/     experimental Agent prompts
schemas/     structured Agent output schemas
tests/       tests and small sanitized fixtures
scripts/     thin CLI wrappers around src/
experiments/ lightweight reports and metrics only
```
