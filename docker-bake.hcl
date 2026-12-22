variable "RELEASE_CACHE_TAG" {
  default = ""
}

target "default" {
  matrix = {
    image = ["backend", "setup", "frontend"]
  }
  name      = image
  target    = image
  platforms = ["linux/amd64"]
  tags      = ["obiad-${image}:local"]

  args = RELEASE_CACHE_TAG != "" ? { BUILDKIT_INLINE_CACHE = "1" } : {}
  cache-from = RELEASE_CACHE_TAG != "" ? [
    "type=registry,ref=ghcr.io/wiktor-jedski/obiad-${image}:${RELEASE_CACHE_TAG}"
  ] : []
  # Always check for Alpine security updates, even on a cache hit.
  no-cache-filter = ["runtime", "setup-runtime", "frontend-runtime"]
}
