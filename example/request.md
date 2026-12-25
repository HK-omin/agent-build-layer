# Request

> Fictional requester and fictional documentation. The task was picked for this example.

I maintain a small folder of Markdown guides. When someone renames or moves a file, links to it from the other guides break and nobody notices until a reader complains. I want a small script that tells me which links are broken before I publish.

- **Why now:** we are about to reorganise the folder.
- **How often it goes wrong:** two or three times a month.
- **What it costs:** about twenty minutes each time, to find the link, fix it and answer the reader.
- **What exists:** the guides in `docs/`. There is no check today.
- **Settled:** Python 3, standard library only, no network access. Only links to files inside the folder matter; links to websites are out of scope. The script reports and never changes a file.
