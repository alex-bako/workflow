---
name: aw-design-system
description: Audit, reuse or define an app's design system before prototyping or changing UI. Map semantic tokens, themes, primitives and component states to the app's real sources. Keep the rules in the app.
---

# Design system

Read the [shared contract](../../references/workflow.md). Work in the application
repository. A standalone system request can start without a feature. For a
feature, limit work to its surfaces, modes and states. Skip non-visual work.

1. Find the app's instructions, design docs, token sources and generated outputs,
   theme providers, components, previews and tests. Trace a similar shipped screen
   to the actual import, variant and token behind each relevant control. Check
   platform differences. A name match or screenshot alone cannot prove reuse.
2. Identify which source owns each value and the direction of generation. Preserve
   the current pipeline. Reuse an existing component, then a supported composition
   or variant. Flag a missing capability with evidence before proposing a new
   primitive. If sources disagree, [grill](../../references/grilling.md) the
   material choice and keep both references until settled.
3. For a new system, start with one representative screen and the few decisions
   it forces. Propose foundations (color, type, space, shape and motion as needed),
   semantic tokens by mode and reusable primitives. Give each token a name,
   type, value or alias, unit where relevant, and a consuming element. Prefer
   semantic roles over raw values at the point of use. Name the states and behavior
   each primitive owns, including focus, contrast, touch targets, text scaling and
   reduced motion where applicable. Show them together in a sample or state table.
   For each proposed primitive, label its parts, what the caller supplies,
   allowed combinations and fallback when content grows. Exercise the same
   control in contrasting states on the representative screen before
   generalizing. Document where a composition is sufficient.
   Keep the proposal provisional until the operator accepts it.
4. Write or update the app's system reference. For each relevant role give its
   token/alias, mode values or source, component and variant, usage, and how to
   preview or verify it. Link existing definitions instead of copying a palette.
   Trace one real element per pattern from foundation through semantic role to
   component and variant. Only add a component token when it carries a distinct
   decision. Include icon and content conventions where they affect the task.
   For a shared change list affected consumers, migration and compatibility,
   the old token's retirement condition and checks in each affected mode.
   When interchange helps, map types, units, aliases and modes explicitly using
   the [design handoff](../../references/handoff.md#portable-design-sources).
   Keep app-specific values and instructions out of the plugin and global profile.
5. Follow each changed alias to a resolved value in each affected mode.
   Flag cycles, missing values, unintended fallbacks and overrides that
   bypass the role even when the current colors match. For a migration,
   compare the same consumer before and after the change. Verify an
   unaffected consumer too. If only a proposal exists, specify the check
   and leave its result open.
   Check every proposed screen element maps to an existing or proposed primitive.
   Report gaps, decisions, status and the app-local path. Under planning scope,
   leave production tokens, code and dependencies untouched. Implementing a
   reusable primitive belongs to its first consuming slice unless separately
   authorized. Hand the mapping to `aw-design` when design work is in scope.
