# nnunet-agent-planner

Research + prototype + skill productization monorepo for evaluating LLM agents as nnU-Net experiment planners.

This repository implements Stage 1 first:
- build the monorepo skeleton
- verify SSH-based remote execution
- only then move to nnU-Net fingerprint and default plan operations

Current Stage 1 default:
- execution mode: `Mode B`
- executor backend: `SSHExecutor`
- first milestone: remote project-directory verification

`Mode B` means the local Windows workflow drives execution through a remote Linux environment. `SSHExecutor` is the backend that runs the Stage 1 remote verification step over SSH. See `docs/execution_chain.md` for the execution-chain details.
