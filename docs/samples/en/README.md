English | [简体中文](../zh-CN/README.md) | [日本語](../../../skills/explanatory-diagrams/samples/README.md)

# Sample Gallery

This page lists all 37 samples and the technique each one demonstrates. These are English translations of the Japanese samples bundled with the skill: the layout is identical and only the labels are translated (screenshots inside `design-before-after` remain in Japanese).

The skill itself ships only the Japanese samples and the [Japanese gallery](../../../skills/explanatory-diagrams/samples/README.md). Agents discover that index from [SKILL.md](../../../skills/explanatory-diagrams/SKILL.md) and borrow visual patterns that fit the subject—the samples are inspiration, not rigid templates. This English page is documentation only and is not bundled in the skill.

## Categories

The samples are organized into three groups:

- **Change presentation patterns**: Layout techniques (such as before/after comparisons) that combine with any diagram notation.
- **Refactoring explanations**: Presentation patterns applied to common refactoring scenarios.
- **Diagram types**: Reference examples for specific notations and subjects (architecture, sequence, state machine, and more), without before/after splits.

For instance, when explaining an AWS infrastructure change, an agent can combine the **AWS architecture diagram** notation with the **Overlay the diff on one diagram** pattern.

Shape-based samples share a fictional online store (orders, payments, and shipping). The design change and color palette samples use a fictional household-goods admin UI built with AntD, whose source lives in [`tests/skill-evals/explanatory-diagrams/sources/mock-admin-ui/`](../../../tests/skill-evals/explanatory-diagrams/sources/mock-admin-ui/) (the "before" palette reflects AntD's computed defaults). All names, figures, and business rules are fictional.

Every sample is a `.drawio.svg` file that opens directly in draw.io for editing. Color, line, and symbol conventions are documented in [references/drawio-style.md](../../../skills/explanatory-diagrams/references/drawio-style.md) (Japanese).

## Change presentation patterns

### Compare side by side

Use when structural differences are the main point. Both sides share the same structural frame (here, horizontal layer bands) so only what changed draws the eye, paired with count changes such as "3 → 1".

![Side-by-side before/after diagram of a change from the UI calling external APIs directly to going through a service layer, titled "Move payment and restock into OrderService; the UI calls 1 part"](before-after-split.drawio.svg)

### Overlay the diff on one diagram

Use when only a small portion of a larger system changes. Start from the post-change diagram and overlay additions (blue outlines) and removals (gray dashed lines with ✕).

![AWS architecture diagram with the diff overlaid, titled "Offload email to SQS and Lambda, responding without waiting"](before-after-diff.drawio.svg)

### Compare design changes on screenshots

Use for visual updates such as colors, spacing, or border radii. Place before/after screenshots side by side (or stacked vertically for wide components), outline modified elements with numbered boxes (orange here), and map each number to a value comparison table.

![Before/after screenshots side by side, titled "Match date range fill, focus ring & link color to store"](design-before-after.drawio.svg)

### Compare color palettes before and after

Use when updating a theme's color scale (background, border, fill, text) across steps. Align scale steps into columns, stack before/after rows for modified colors while showing unchanged colors once, and highlight problem steps (orange) alongside updated values (blue).

![Before/after color palette titled "Define 10 primary steps to remove gray steps"](palette-before-after.drawio.svg)

### Compare amounts by size

Use when quantitative shifts—such as lines of code—are the focus. Stack blocks scaled proportionally to each value with an explicit scale note, and use arrows to show whether each block stays, moves, or gets absorbed.

![Before/after blocks sized by line count, titled "The order edit page's hook goes from 160 lines to 70"](before-after-amount.drawio.svg)

### Compare edit points for adding a feature

Use in refactorings or design proposals to show that future feature work takes fewer edits. Pick one representative feature and place the required files and lines side by side as code snippets before and after the change.

Shade only the added lines (orange before, blue after), number files in editing order, draw eliminated files with dashed borders, and summarize total files and added lines in a "before → after" table below.

![Code snippets side by side showing the lines to write to add a "Duplicate" Server Action to the product list, before and after removing ProductPage, titled "Drop ProductPage, and adding a Server Action takes half the lines"](before-after-edit-points.drawio.svg)

### Compare code in aligned rows

Use when showing how both the code written to add a new item and the runtime code that consumes it change structurally. Place before/after code snippets side by side and align them into matching rows by role (definition, label, color, etc.), with per-item edits at the top and one-time logic at the bottom.

Trim each row to only the essential lines, highlight differing tokens in bold color (orange before, blue after) while muting unchanged code in gray, and write a one-line caption beneath each snippet rather than inline code comments. Use an empty dotted box whenever a row exists on only one side. Unlike "Compare edit points for adding a feature" (which counts files and lines), this layout contrasts structure row by row.

![Code side by side in aligned rows, showing what to write to add an "On hold" order status, before and after moving the label, color, and allowed next statuses into one status definition](before-after-code-layers.drawio.svg)

### Compare API specs before and after

Use for API contract changes such as adding endpoints, removing response fields, or introducing error cases. Draw each endpoint as a card divided into OpenAPI sections (Path parameters, Request body, Response 200, Errors) and place before and after side by side. Each card header shows the HTTP method badge, path, and Auth requirement; the body uses three columns (name, type, description) with indentation for nested fields.

Align matching rows horizontally and reserve space for single-sided rows or endpoints with empty dotted boxes (see 「図の組み立て」 in [references/drawio-style.md](../../../skills/explanatory-diagrams/references/drawio-style.md)). Label each side with its baseline ("Before: after …") and "After: this PR". Additions appear in blue, while removals use gray dashed borders, strikethrough text, and bold migration notes in the description column.

![Order details API cards in OpenAPI sections side by side, showing the internal note and cost fields moved out of the member API to the admin-only GET /admin/orders/{order_id}](api-before-after.drawio.svg)

### Stack added parts across layers above an unchanged foundation

Use for domain feature PRs that span multiple layers (UI, domain module, DB) without modifying shared foundations or the design system. Anchor the bottom with a gray band for the unchanged shared foundation, and place existing items (white) beside newly added items (blue) in each upper layer. Draw public module entry points straddling the layer borders so downward call direction and reuse of shared packages are immediately clear.

![Layer scope diagram of the Gift-Wrap Option PR, showing changes stacked across UI, Domain, and DB layers above an unchanged Shared Foundation](layer-stack-pr.drawio.svg)

## Refactoring explanations

### Move where state lives

Use when extracting state out of a hook or module into a dedicated owner. Highlight the moved state (orange) and its new home (blue), noting that total state count remains unchanged.

![Side-by-side before/after diagram titled "Extract 3 states from useOrderEditor into useDraft"](refactor-move-state.drawio.svg)

### Make names consistent

Use for pure rename refactorings. Break names into segments in a table to contrast rule-breaking names with the standardized forms, alongside any call-site changes.

![Rename diagram titled "Align useOrderEditSave with useOrderSave per naming rules"](refactor-rename.drawio.svg)

### Extract and export functions

Use when moving file-private helpers into a shared exported module. Draw existing callers with solid lines and future callers planned for follow-up PRs with dashed lines.

![Side-by-side before/after diagram titled "Extract order-table converters to orderTableConverters.ts"](refactor-extract-module.drawio.svg)

### Share state

Use when consolidating duplicated per-component state into a single shared state. Emphasize the count reduction (3 → 1) and leave dashed outlines where the old copies lived.

![Side-by-side before/after diagram titled "Combine per-table saving state into one shared state per order"](refactor-share-state.drawio.svg)

### Remove a copied value passed across stages

Use when removing a redundant derived value copied across pipeline stages so every consumer reads the source field directly. Divide data, readers, and outputs into horizontal bands and overlay before/after on one diagram, marking removals with orange dashed lines and strikethrough and new direct reads in blue.

![Before and after overlaid in one diagram, titled "Remove passed-around display_name and read name directly"](refactor-remove-duplicate.drawio.svg)

### Align a single outlier with a shared mechanism

Use when most screens or modules already follow a shared hook or abstraction and a PR brings the remaining outlier into line. Collapse the conforming `N − 1` items into a single grouped box rather than repeating identical boxes, place the `1` outlier beside it, and contrast how all `N` items converge onto one path after the change. Reserve an empty dotted slot in bypassed bands to preserve row alignment, and call out any legitimate out-of-scope exceptions explicitly at the bottom.

![Side-by-side before/after diagram titled "Align a Single Outlier Form with the Shared Save Hook", showing 4 conforming forms plus 1 custom ReturnForm converging onto useSaveAction](refactor-align-outlier.drawio.svg)

## Diagram types

### AWS architecture diagram

Explains service placement and redundancy using AWS icons, grouping containers (Region, VPC, AZ, subnet), and numbered request flows.

![AWS architecture diagram titled "Order API deployed across 2 AZs to accept orders even if one fails"](aws-architecture.drawio.svg)

### Sequence diagram

Traces time-ordered interactions among multiple participants using distinct arrows for synchronous calls, async messages, and responses, together with activation bars and `alt` frames.

![Sequence diagram titled "Flow: order confirmation, external payment, Webhook notification"](sequence.drawio.svg)

### State machine diagram

Models states alongside the events, guards, and actions driving transitions, formatted as `event [guard] / action`.

![State machine diagram titled "Order status: from awaiting payment to delivered, cancelled, or returned"](state-machine.drawio.svg)

### C4 container diagram

Shows the applications, databases, and external services that compose a system, labeling each connection with its purpose and `[technology]`.

![C4 container diagram titled "Containers linking Web App, Admin, Order API & external systems"](c4-container.drawio.svg)

### ER diagram

Documents tables, columns, keys, and cardinality relationships, pairing crow's-foot notation with a symbol legend and design notes.

![Tables for orders, order items, payments, and more, titled "ER diagram: customers, addresses, orders, items, products, payments"](er-diagram.drawio.svg)

### Business flow (BPMN)

Maps cross-role workflows and decision branches using swimlanes for ownership and distinct icons for human vs. system tasks.

![Business flow titled "Flow: buyer return request, auto-approval, inspection, and refund"](business-flow.drawio.svg)

### Euler diagram (sets and elements)

Visualizes how combinations of conditions include or exclude items, using circles for sets, dots for elements, and an accompanying evaluation table.

![Euler diagram titled "Email recipients: subscribed with valid address, minus opt-outs"](euler-sets.drawio.svg)

### Components and state

Shows which UI components own each piece of state and which read or write it, distinguishing state categories by border style (solid, dashed, dotted).

![Component tree and where state lives, titled "State ownership and read/write flow in order edit components & store"](state-ownership.drawio.svg)

### Code and runtime values

Explains branching logic where execution paths or return values vary by input, aligning each code line horizontally with evaluated values across inputs.

![Code and the values evaluated for 3 inputs, titled "shippingFee condition checks and execution flow across 3 inputs"](code-trace.drawio.svg)

### Timeline and deadlines

Illustrates time-driven rules such as expirations, timeouts, and retry intervals. Plot events as dots on a scaled timeline, draw arrows to each resulting deadline with labels at the arrow tips, and summarize the rules beside the timeline.

![Timeline where a cart hold's deadline is extended by each action and released when actions stop, titled "Release a cart hold 15 minutes after the last action"](timeline.drawio.svg)

### Test items

Summarizes what a PR verifies by user, action, and condition, grouped by verification angle (permissions, accepted inputs, cross-screen impact). Each row lists the expected outcome and verification method using chips for automated test layers vs. manual checks (orange-bordered chips with compact steps beneath the expected outcome).

![Table of test items for the cancel-order API, grouped into who can cancel, which orders can be canceled, refund and stock, and effect on other screens](test-items.drawio.svg)

### Test items across layers

Use in stacked PRs split by layer (DB, domain functions, API) to show which behaviors this PR verifies and which are already covered in lower PRs. Rows represent behaviors and columns represent layers, with each cell listing the test count and expected outcome (or "―" if untested in that layer—rows with "―" across all lower layers are verified for the first time in this PR).

Unlike "Test items" (one row per test), this matrix uses one row per behavior to compare coverage horizontally (for single-layer PRs, "Test items" is simpler). Here, this PR's column header uses a thick border and lower-PR cells reference their row IDs. Blue borders mark success, orange fills mark error rejections, white marks no-op results, and gray marks "―", keeping behaviors whose outcomes vary by layer (such as C-02) on a single row.

![Table of test items for the cancel-order API, with behaviors as rows and the DB permission, order function, and API layers as columns](test-items-by-layer.drawio.svg)

### State × event table (exposing sneak paths & undefined cells)

Use at design time to uncover forbidden transitions (sneak paths) and undefined combinations that stay hidden in transition graphs. Place current states as rows and events as columns, classifying every cell into 5 categories: valid transitions (blue), forbidden rejections (orange), idempotent no-ops (white), impossible pairs (gray `―` with footnotes), and undefined specs (dotted blank slots left unfilled for review; see [practices/exhaustive-grid](../../../skills/explanatory-diagrams/practices/exhaustive-grid/README.md)). Swapping the axes to roles × actions applies the same pattern to permission audits.

![Order state × event table classifying all 36 cells across 6 states and 6 events into valid transitions, 409 rejections, no-ops, impossible cells, and undefined gaps](state-transition-table.drawio.svg)

### Boundary value map (number line & open/closed bounds)

Use to organize threshold rules over numeric ranges and derive Equivalence Partitioning and Boundary Value Analysis (EP/BVA) test inputs. Align multiple rule thresholds on a single non-linear number line, distinguish closed (filled circle) vs. open (hollow circle) bounds with shapes, stagger test pins on both sides of each boundary, and list spec-silent inputs (negatives, decimals) in a dotted slot.

![Boundary value map of order totals showing invalid, standard, coupon, free-shipping, and over-limit partitions with open/closed endpoint circles and staggered test pins](boundary-values.drawio.svg)

### Condition combination grid (collapsed decision grid)

Use when 3–4 interacting factors govern an outcome and you want to reveal Don't-Care factors and invalid constraint combinations at a glance. Arrange 16 cells in 1-factor Gray-code adjacency and wrap identical adjacent regions in bold outlines (R1–R5) paired with concise rule rows—extending beyond the 3-set limit of Euler diagrams.

![16-cell shipping condition grid across 4 factors with bold outlines collapsing identical outcomes into 5 rules](condition-grid.drawio.svg)

### Concurrency interleaving grid

Use to explain race-condition counterexamples, test delay-injection points, and locking fixes. Place shared state (such as `products.stock`) in the center column with two concurrent requests aligned across time rows (`t1–t5`), contrasting the unguarded bug (orange race window) against an atomic conditional `UPDATE` (blue) above an explicit invariant oracle.

![Side-by-side concurrency interleaving grids comparing unguarded double-booking (stock = -1) with conditional UPDATE (409 Conflict) around shared products.stock](concurrency-interleaving.drawio.svg)

### Spec coverage bands

Use to audit whether specification clauses are backed by test cases and whether legacy tests have lost their spec basis. Place spec sentences on the left with numbered blue highlight bands aligned horizontally to test cases on the right, exposing uncovered clauses in orange and orphan tests in gray dashed frames.

![Order cancellation spec clauses aligned horizontally with mapped test cases, highlighting 1 uncovered clause in orange and 1 orphan legacy test in gray](spec-coverage-bands.drawio.svg)

### UI-to-code mapping

Use for code onboarding and E2E oracle design when connecting UI elements to front-end state, APIs, and DB columns in one view. Put a numbered UI frame (swappable with a real PNG screenshot) on the left and trace horizontally across Hooks, APIs, and DB tables—distinguishing Read (blue hollow arrows) from Write (orange solid arrows) plus cache invalidation.

![Order detail UI elements 1–4 traced horizontally through Hooks, APIs, and DB columns with blue read flows, orange write flows, and cache invalidation](ui-to-code-mapping.drawio.svg)

### Test double boundaries & verification spans

Use to visualize which production layers each test tier (Unit, Integration, E2E) exercises with real code versus test doubles (Stubs, Fakes, Sandboxes). Stack production layers on the left, draw blue vertical spans for real execution beside dotted mock cutoffs, and highlight seams never crossed with real components in orange dashed lines (contract gaps).

![Test double boundary diagram across 5 production layers and Unit, Integration, and E2E tiers, highlighting 2 contract gaps in orange](test-double-boundary.drawio.svg)

### Side-effect & compensation symmetry map

Use when a flow mutates multiple resources (inventory, points, coupons, payment auth, notices) and you need to verify rollbacks, cancellations, and partial returns for missed reversals or asymmetric rules. Lock resources as rows and contrast forward mutations against symmetric rollbacks (blue), intentional asymmetries (orange), unexecuted steps (gray `―`), and TBD rules (dotted `?`).

![Compensation symmetry map locking 5 order resources as rows across Confirm, Auth Rollback, Cancel, and Partial Return to surface asymmetries and TBD gaps](compensation-symmetry.drawio.svg)

### Defense-in-depth & constraint pass-through map

Use to analyze which layers (UI, API, Domain, DB) enforce validation or authorization and where gaps allow invalid requests to slip through. Draw active guards in blue and pass-through layers as dotted slots; rows guarded only in the UI pierce straight to the right in orange, pinpointing where direct API tests or idempotency keys are required.

![Defense-in-depth map tracing 4 invalid inputs across UI, API, Domain, and DB layers, exposing a double-submit breach piercing straight to DB in orange](defense-in-depth.drawio.svg)

### Changed functions × reachable entrypoints grid

Use in refactoring or shared-logic PRs to map modified functions against reachable APIs, UI screens, and batch jobs alongside test-tier tags. Direct (blue fill) and indirect (blue border) impacts with no test-tier tag stand out in orange as regression test gaps.

![Impact reachability grid mapping 4 changed functions against 5 entrypoints with test-tier tags and 2 untested regression gaps in orange](impact-reachability-grid.drawio.svg)

## Adding a sample

Follow the steps in the [Japanese gallery](../../../skills/explanatory-diagrams/samples/README.md#サンプルの追加). Whenever you add a sample, add matching English and Simplified Chinese versions under `docs/samples/en/` and `docs/samples/zh-CN/` and update all three indexes to keep them in sync.
