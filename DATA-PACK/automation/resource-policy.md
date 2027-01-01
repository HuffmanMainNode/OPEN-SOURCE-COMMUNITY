# Automation Resource Policy
Default automation should be event-driven, short-lived and idle when no authorized task exists. This repository requires no always-on daemon.

Worker implementations must define configurable limits for CPU, memory, disk/workspace, network egress, process count, wall-clock timeout, concurrency, artifact size and retention. Numeric defaults must be measured and documented by the implementing project; this policy invents no benchmark figures.

Prefer local CLI tools and small dependency footprints. Heavy runtimes, containers, model downloads and background services must be optional and justified. Record hardware, OS, architecture, toolchain, commit and method for resource measurements. Separate idle, startup, peak and steady-state results.
