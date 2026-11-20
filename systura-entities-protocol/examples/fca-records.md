# SYSFCA records

Each block belongs to the named model. Entity files use their full ID plus .md.
Together these records define the example's members and two decomposition views.

## model.md

```markdown
# SYSFCA Concept-based viewer grouping

Revision: 1

## Purpose

Explore publication responsibilities through shared concepts and code organization.

## Subject

The publication viewer.

## Scope

Publication, rendering, and their source module. No runtime or below-function nodes.

## Membership criteria

Include the abstractions needed to explain publication and rendering in both views.

## Origin

Illustrative FCA-derived interpretation, not generated output.
```

## vocabulary.md

```markdown
# SYSFCA Vocabulary

## Kind labels

## Decomposition keys

### logical-structure

Composition by responsibility in publication.

### code-organization

Composition of independently described abstractions in source organization.
```

## Entities

```markdown
# SYSFCA-publication Publication

## Definition

Coordinates making a prepared representation available to the user.

## Boundary

Includes delivery coordination and rendering responsibility; excludes persistent retention.

## Identity rationale

Publication needs independent reference as the responsibility grouping.

## Relationships

### part-of SYSFCA-viewer-module code-organization

Publication belongs to the viewer source module.
```

```markdown
# SYSFCA-rendering Rendering

## Definition

Constructs a user representation from prepared publication content.

## Boundary

Includes representation construction; excludes delivery coordination and retention.

## Identity rationale

Rendering has independently discussable behavior within publication.

## Relationships

### part-of SYSFCA-publication logical-structure

Rendering is a constituent publication responsibility.

### part-of SYSFCA-publication code-organization

The rendering operation is contained in the publication source abstraction.
```

```markdown
# SYSFCA-viewer-module Viewer module

## Definition

Groups publication code for the viewer.

## Boundary

Includes publication and its rendering operation; excludes persistence modules.

## Identity rationale

The module needs identity to express the code-organization view.
```

The two rendering links have distinct identities because their keys differ. They
do not assert ownership or shared lifecycle. The example creates no runtime objects.
