# Practical tutorial implementation

The owner approved the six-step tutorial and requested separate website pages, supporting SGK links, original explanatory graphics, and a prominent starter-prompt guide.

## Scope delivered

- `/start`: explains how to use the canonical bootstrap prompt, required inputs, expected initialization, and human authorization boundaries.
- `/learn/planning`, `/learn/specialists`, `/learn/requirements`, `/learn/architecture`, `/learn/sprints`, `/learn/release`: practical instructions, expected outcomes, checkpoints, numbered process diagrams, and governing-rule links.
- Home and sidebar entry points; previous/next tutorial navigation; tutorial search integration.

The website tutorial is explanatory guidance. It does not modify governance authority, approve a release, or introduce automated enforcement. Original process diagrams are implemented as accessible HTML/CSS; the training deck is unchanged.

## Verification

- Production build and TypeScript check passed.
- Eight routes (home plus seven new pages) returned successful responses.
- 179 rendered handbook/navigation links were checked, including referenced section anchors.
- Tutorial content appears in search; unknown tutorial routes return 404.
- Homepage rendered in the local browser preview.

## Delivery boundary

The tutorial is published internally at `http://dtiappsintdev/SGK/`. It currently permits anonymous access within the City network. Website files are stored in `D:\sgk`, while revision suggestions persist separately in `D:\sgk\data`. The revision form requires a submitter name and `@cabq.gov` email address and stores both with the proposal. This supplies contact attribution but does not authenticate the claimed identity. Word/PDF downloads are unchanged.
