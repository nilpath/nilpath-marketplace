# Change views

Three views show the reader what a change does before they approve it. The boundary view shows what consumers can call, run, receive, or see. The structure view shows which parts of the system the change touches. The data view shows how stored data changes. The sign-off proposal, the architect rationale, and the Multi-phase plan each say where the views go. This file says what each view holds, when it appears, and how to draw it.

## Markers

Every view marks each element it shows.

| Marker | Meaning |
| --- | --- |
| `+` | Added. |
| `~` | Changed. |
| `-` | Removed. |
| No marker | Unchanged. Shown only to place a marked element. |

A `diff` fence has no `~`. Write a changed line as the old line marked `-`, then the new line marked `+`.

In a Multi-phase plan, add the id of the PR that lands each marked element, such as `(PR2)`. Put it at the end of a `diff` line or a table cell. In a diagram, put it inside the quoted label or the field comment. An owner finds its PR's share of every view by that id. Inside Appendix E, name each view with a bold lead-in, not a heading. The plan checker rejects any other second-level heading there.

## Choose the views

A consumer boundary is anything that people, other systems, or separately released parts of this system call, run, receive, or see. Answer three questions from the change map. Each answer gives one view or none.

| Question | Answer | View |
| --- | --- | --- |
| Does the change add, remove, or change an element of a consumer boundary? | Yes. | Boundary view. |
| | No. | None. |
| Which owned parts does the change touch? | The zoom table below gives the level. | Structure view at that level, or none. |
| Does a stored entity, field, relationship, index, or cache change? | The set of entities or relationships changes. | Data view as an `erDiagram`. |
| | Only fields, indexes, or caches change. | Data view as a `diff` fence. |
| | Existing records must be copied, moved, or recomputed. | Add the transition table to the data view. |
| | No. | None. |

A same-function fix gets no view. Its proposal stays the few lines the sign-off contract names. A fix that makes the system meet its existing contract does not change the boundary.

In any other proposal, and in a plan's Appendix E, account for all three views. When the table gives no view, write one line where that view would go that says so and why. Write unknown for a fact you have not checked. Do not write unchanged.

### Zoom level

Count the owned parts the change touches. Skip a datastore whose only change is in the data view. Draw one structure diagram at the first level that matches.

| Touched parts | Level |
| --- | --- |
| Only where containers run changes, such as hosts, regions, or managed infrastructure | Deployment, with one `subgraph` per node and its containers inside |
| Two or more of your software systems, or ownership moves between them | System context |
| Two or more containers of one system, or one container whose connection to an outside system or person is added, removed, or changed | Container |
| Two or more components of one container | Component |
| Code inside one component | No structure view |

A container is a separately deployed or run unit, such as a service, a web app, a CLI, a job runner, or a datastore.

## Boundary view

Write one `diff` fence per boundary kind the change touches. Write each element in the notation its consumer reads.

| Kind | Write each element as |
| --- | --- |
| REST API | `METHOD /path -> status Type`, then one field per line with its type. |
| RPC API | `Service.Method(Request) -> Response`, then one field per line with its type. |
| CLI | The command synopsis, then one option per line with its default. |
| Library or package | The public signature in the package's language. |
| Events or webhooks | `inbound` or `outbound`, the event or endpoint, the other party, then one payload field per line. |
| Config or file format | The keys in the file's own syntax, each with its default or `required`. |
| UI screen | One line per region of the screen, top to bottom, as `[Region] content`. |

After each fence, say who must act because of it and what they must do, or that nobody must. A removed element and a new required element both make someone act. When a screen or a region is added, removed, or moved, add a `text` fence below the outline with a wireframe of the screen after the change, twelve lines at most, with the marker on each changed region.

## Structure view

Draw a Mermaid `flowchart LR`. Show each touched element and every element directly connected to it. Include the unchanged neighbors that the change does not involve. They show the reader what surrounds the change. Keep the diagram to about twelve boxes. When many boxes change the same way, draw one box that names the pattern and the count. Give each box an id that names it and a quoted label. Start each touched label with its marker and a few words on what changes. Label each added, changed, or removed arrow the same way, in quotes, with what crosses it. At component level, group a layered container's components in one `subgraph` per layer.

End each touched box line with `:::added`, `:::changed`, or `:::removed`, and end the diagram with these three definitions, so a renderer colors the markers.

```text
classDef added fill:#dafbe1,stroke:#1a7f37,color:#1f2328
classDef changed fill:#fff8c5,stroke:#9a6700,color:#1f2328
classDef removed fill:#ffebe9,stroke:#cf222e,color:#1f2328,stroke-dasharray:5 3
```

## Data view

In a `diff` fence, give each entity an unmarked name line, then one field per line with its type and key. Write an index or a cache on its own line with what it covers.

In an `erDiagram`, draw the touched entities and the entities they relate to. Put each field's marker in its comment, such as `"+ added"`. Put each relationship's marker at the start of its quoted label. Mark an added or removed entity in a quoted alias on its own block, such as `Carrier["+ Carrier"] { ... }`. Use the plain entity name in relationship lines.

In the transition table, write one row per state the stored data passes through, starting with today.

| Step | Stored data after the step | Who reads and writes | Undo |
| --- | --- | --- | --- |

Write the step that reverses each row in Undo. Write `None` when nothing reverses it. Leave Undo empty in today's row.

## Without a renderer

Which harnesses render Mermaid is not verified. Write the source so it reads as a list. Put one box per line, with its marker first in the label, and one arrow per line. Keep styling to the `:::` suffix and the closing `classDef` lines. A `diff` fence reads as plain text everywhere.
