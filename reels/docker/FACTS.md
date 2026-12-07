# FACTS · How Docker works

| # | Claim as shown/said | Source | Wording relied on | Date |
|---|---|---|---|---|
| 1 | A Dockerfile is a text recipe of instructions that builds an image | Docker docs, "Dockerfile reference" (docs.docker.com/reference/dockerfile) | "A Dockerfile is a text document that contains all the commands a user could call on the command line to assemble an image." | checked from training knowledge, not re-fetched |
| 2 | An image is a read-only template; a container is a runnable instance of an image | Docker docs, "Docker overview" (docs.docker.com/get-started/docker-overview) | "An image is a read-only template with instructions for creating a Docker container." / "A container is a runnable instance of an image." | as above |
| 3 | Containers share the host's kernel; virtual machines each run a full guest OS | Docker docs, "What is a container?" | containers "share the host system's kernel" (Linux); VMs include a full OS | as above |
| 4 | `FROM`, `COPY`, `RUN`, `CMD` and `docker build -t` / `docker run` syntax | Docker docs, Dockerfile and CLI references | standard syntax | as above |

## Illustrative (labelled or obviously schematic)
- `Python 3.12` on the laptop vs `Python 3.8` on the server: example of a version mismatch.
- "ten" identical containers: an example count.
- Box x-ray layers (python / libraries / code): simplified picture of image layers.

## Not claimed
- No start-time number ("in seconds" is said as a rough scale, not a measurement).
- No claim about Docker Desktop on Mac/Windows (which runs a small Linux VM underneath).
