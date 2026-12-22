FROM docker.io/alejandroromeroa/pdf2markdown@sha256:925e02c563fa28fa09898b530eac77d0a4a932fc0938cbe7f19dbcfd5cf075e5

USER 0:0
RUN test "$(cat /etc/apk/repositories)" = "$(printf '%s\n' https://cdn.alpinelinux.org/v3.25/main https://cdn.alpinelinux.org/v3.25/community)" \
    && apk upgrade --no-cache \
    && test "$(cut -d. -f1,2 /etc/alpine-release)" = 3.25

USER 10001:10001
