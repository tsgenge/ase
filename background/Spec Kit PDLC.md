# Why ASE over Spec Kit

- Does not handle known or unknown uncertainty well.
	- Assumes its possible to understand a problem by *thinking about it*. Engineering is the application of scientific method to create a hypothesis and experiment to prove it *wrong*.
	- Unknown unknowns can only be discovered during execution. These cannot be handled in speckit.
- Moves the terrain (the code) to match the map (the spec).
	- This leads to dangerous changes in complex systems with poor abstraction and validation. "Tunnel Vision" paradox causes localised solutions to meet specification without handling information discovered (every time, learning paradox) by the agent.
	- Converge (the PR step) checks the code against the spec, plan and tasks. If the code does not match the spec, it is **only permitted** to change the tasks, not the spec or plan. Note convergence will only inspect the named artifacts from the previous step, and will not check outside it (so the terrain changed should be limited to the updated artifacts).
	- Engineers are not involved in convergence.
	- Agents produce code that is more likely to require re-work (by humans or agents), which is inefficient and costly.
- The core process has no step whose output is “the spec was wrong, stop, or change it.”
- Decisions during execution are not recorded, pulled back into learning (no feedback or learning loop).
- Creates a paper trail for a guess, not grounded in experimental feedback.
- Core does not recognise that an idea may be a *bad idea*.
- Spec Kit is good for known, small scope works such as simple bug fixes.
	- Can an engineer **just update code and tests faster** than all this machinery in Spec Kit?
	- SpecKit still produces a load of artifacts!
- Convergence does not run tests. It checks the code against the spec (spec, plan, tasks).
- Convergence does not run deterministic checks.