# syntax=docker/dockerfile:1
FROM golang:1.27.5-alpine@sha256:8a75a689dd0c842764e6df05ff6d8a06fd2c2824f3668352f747bef28e6b39fa AS go-build
WORKDIR /src/backend
COPY backend/ ./
COPY api/ /src/api/
# Share compiled packages with the generator and fetch only release dependencies.
ENV CGO_ENABLED=0 GOFLAGS="-trimpath -mod=readonly"
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build \
    go generate ./internal/transport && \
    go build -ldflags='-s -w' -o /out/ ./cmd/server ./cmd/dbsetup ./cmd/catalogload ./cmd/catalogcheck ./cmd/dbbootstrap

FROM alpine:3.23@sha256:469c9ea410b9215eaee7976ba6c0639039b444be8e5d638f7abbada189971eb2 AS runtime
RUN apk upgrade --no-cache && addgroup -S obiad && adduser -S -G obiad obiad

FROM runtime AS backend
COPY --link=true --from=go-build /out/server /usr/local/bin/server
USER obiad
EXPOSE 8080
ENTRYPOINT ["server"]

FROM runtime AS setup-runtime
RUN apk add --no-cache python3

FROM setup-runtime AS setup
COPY --link=true --from=go-build /out/dbsetup /out/catalogload /out/catalogcheck /out/dbbootstrap /usr/local/bin/
COPY deploy/validate_release.py deploy/setup.sh /opt/obiad/
COPY .release/catalog.json .release/release.json /opt/obiad/release/
# Keep the same independent photo layer in setup and frontend.
COPY --link=true .release/images/ /opt/obiad/release/images/
COPY .release/recipe-assets/index.json /opt/obiad/release/recipe-assets/
COPY .release/recipe-assets/public/ /opt/obiad/release/recipe-assets/public/
USER obiad
ENTRYPOINT ["/bin/sh", "/opt/obiad/setup.sh"]

FROM oven/bun:1.3.14-alpine@sha256:5acc90a93e91ff07bf72aa90a7c9f0fa189765aec90b47bdbf2152d2196383c0 AS frontend-build
WORKDIR /src/frontend
COPY frontend/package.json frontend/bun.lock ./
RUN bun install --frozen-lockfile
COPY frontend/ ./
COPY api/ /src/api/
COPY .release/recipe-assets/ /src/.release/recipe-assets/
COPY .release/release.json /src/.release/
RUN test -f /src/.release/recipe-assets/generated-meal-animations.ts && \
    test -f /src/.release/recipe-assets/generated-meal-images.ts && \
    bun --bun run generate:api && \
    OBIAD_RECIPE_ASSETS=/src/.release/recipe-assets \
    OBIAD_CATALOG_ARTWORK=1 \
    VITE_DATA_COMMIT="$(bun -e 'console.log(require("../.release/release.json").dataCommit)')" bun --bun run build && \
    cp /src/.release/release.json dist/

FROM nginx:1.30.7-alpine3.24@sha256:caf4e1e032a20f9c3c5e28fc7f25ffd768ad8677b4975c54193075997b3a97e3 AS frontend-runtime
RUN apk upgrade --no-cache

FROM frontend-runtime AS frontend
COPY deploy/nginx.conf /etc/nginx/nginx.conf
COPY --link=true .release/images/ /opt/obiad/release/images/
COPY --chown=nginx:nginx --from=frontend-build /src/frontend/dist/ /usr/share/nginx/html/
USER nginx
EXPOSE 8080
ENTRYPOINT ["nginx", "-g", "daemon off;"]
