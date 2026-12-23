# Complementary Learning Systems (McClelland, McNaughton & O'Reilly, 1995)

[ML/AI desk](../README.md) · [Notes index](README.md)

- **Kind:** Paper
- **Status:** Explored
- **Sources:** [DOI 10.1037/0033-295X.102.3.419](https://doi.org/10.1037/0033-295X.102.3.419) · [X post by @Kekius_Sage](https://x.com/Kekius_Sage/status/2135539699288576449)
- **Date:** 2026-12-23

*Why There Are Complementary Learning Systems in the Hippocampus and Neocortex: Insights From the Successes and Failures of Connectionist Models of Learning and Memory*, Psychological Review 102(3), 419–457.

## What it is

The paper starts from a classic finding: damage to the hippocampal system wipes out recent memories but leaves remote memories largely intact (Scoville & Milner, 1957). Its account has four parts:

1. New memories are first stored by fast synaptic changes in the hippocampal system.
2. Those changes let the hippocampus reinstate recent memories in the neocortex.
3. Neocortical synapses change only a little on each reinstatement.
4. Remote memory rests on the accumulated neocortical changes.

The computational argument comes from connectionist models. Such models discover the structure shared across a set of items when each item is learned gradually and interleaved with the others. Learned quickly and one at a time, new items overwrite what the network already knew. So the theory splits the work: the neocortex learns slowly, to capture the structure of experience, and the hippocampus learns fast, so new items can be stored without disrupting that structure. Later reinstatement interleaves the new memories with old ones and folds them into structured cortical knowledge.

## What the post says

The post presents the paper as a "blueprint for AGI" that explains "why modern LLMs can't learn on the fly without breaking their weights", and calls it surprising that it has "been sitting there for 31 years". The problem it points to is real and is the paper's central theme: fast learning of new items interferes with previously learned structure, the phenomenon later called catastrophic interference or catastrophic forgetting. The framing is overstated, though. The paper is a well-known foundation of memory research and has long been discussed in machine learning, for example in work on experience replay and on separating fast and slow learning.

## Why it matters to us

It is one of the clearest accounts of how biological memory handles the trade-off between learning quickly and keeping what was learned before, which is exactly the comparison between human memory and model learning that we care about. The fast store plus slow interleaved consolidation pattern is a natural design idea for any system that should keep learning after training.

## Open questions

- How do later updates of the theory (for example Kumaran, Hassabis & McClelland, 2016) change the picture for modern models?
- Which current continual-learning methods (replay, separation of fast and slow weights) map most directly onto the two systems?
