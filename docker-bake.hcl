target "default" {
  matrix = {
    image = ["backend", "setup", "frontend"]
  }
  name      = image
  target    = image
  platforms = ["linux/amd64"]
  tags      = ["obiad-${image}:local"]
}
