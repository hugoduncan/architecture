# Task decisions

These decisions bound task 016. They do not set permanent viewer policy and are
not for transfer into Systura. [Project decisions](project-decisions.md) record
product choices.

## 1. Compare static mockups before the plan

- **Alternatives:** Select a layout from prose; build one layout and iterate;
  compare several static mockups first.
- **Choice:** Compare four static HTML mockups that use the same data.
- **Reason:** The user asked for mockups to discuss options. Static mockups are
  fast to change and do not touch product code.
- **Boundary:** Mockups are discussion material. They are not product code, are
  not tested, and are not packaged with the viewer.

## 2. Keep the read layer unchanged

- **Alternatives:** Change only presentation; also add CLI fields or reads.
- **Choice:** Change only presentation. Keep the six fixed reads and their order.
- **Reason:** The problems are layout problems. Endpoint titles are available from
  the graph read.
- **Boundary:** No changes to `reads.mjs`, the service routes, or the CLI.

## 3. Follow the prototype test budget

- **Alternatives:** One browser test for each acceptance clause; the VIEW-D21 budget.
- **Choice:** VIEW-D21: pure logic tests, a small browser smoke set, and a layout
  check at 1440 px and 320 px.
- **Reason:** The viewer is a prototype (VIEW-R14).
- **Boundary:** Update existing tests that check the replaced layout. Do not
  remove behavior tests.
