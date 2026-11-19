# Operating context

Following the [context guide](../../../../ramora/system-design/context.md), the model separates:

- **Human environment:** the developer supplies code and domain knowledge and uses
  the viewer alongside an editor, terminal, and Git. The viewer does not replace
  semantic judgment or require source editing and Git work to move into it.
- **Interacting systems:** the CLI provides graph data and model operations. Repository
  definitions remain authoritative, Git retains history, and editors and Git tools
  may change the worktree while the viewer is open. Caches are disposable.
- **Constraints:** a compatible local CLI is required. After installation, normal use
  works without Internet access or hosted services and keeps repository content local.
  Manual refresh and one documented compatible CLI version can suffice for the prototype.

These constraints do not select a delivery framework, automatic file watcher, separate
model database, or broad compatibility policy.
