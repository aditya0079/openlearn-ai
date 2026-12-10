# Architecture overview

OpenLearn AI starts with small, replaceable components rather than a large framework.

## Current flow

1. Markdown resources are loaded as `Passage` objects.
2. The query and each passage are tokenized.
3. A simple overlap score ranks candidate passages.
4. The CLI prints excerpts with source filenames.
5. The rubric module independently validates criterion weights and calculates a normalized score.

## Why this baseline?

The initial goal is inspectability. A learner or educator can see which source was retrieved and how a rubric score was calculated. This is not semantic search and it is not a generative model. It may miss synonyms, context, and nuanced meaning.

## Extension points

- Replace token-overlap retrieval with a local embedding index.
- Add an optional model adapter behind a clearly documented interface.
- Keep retrieval provenance attached to generated answers.
- Add educator approval before feedback is shared with learners.
- Store learner data only in an institutionally approved environment, never in this public repository.

Any extension should preserve a no-network core path and provide tests for failure and uncertainty cases.
