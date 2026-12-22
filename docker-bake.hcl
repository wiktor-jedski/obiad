# Only the trusted release job supplies a tag. An empty tag seeds the first cache.
variable "RELEASE_CACHE_TAG" {
  default = null
}

target "default" {
  matrix = {
    image = ["backend", "setup", "frontend"]
  }
  name      = image
  target    = image
  platforms = ["linux/amd64"]
  tags      = ["obiad-${image}:local"]

  args = RELEASE_CACHE_TAG != null ? { BUILDKIT_INLINE_CACHE = "1" } : {}
  cache-from = RELEASE_CACHE_TAG != null && RELEASE_CACHE_TAG != "" ? [
    "type=registry,ref=ghcr.io/wiktor-jedski/obiad-${image}:${RELEASE_CACHE_TAG}"
  ] : []
  # Always check for Alpine security updates, even on a cache hit.
  no-cache-filter = ["runtime", "setup-runtime", "frontend-runtime"]
}
