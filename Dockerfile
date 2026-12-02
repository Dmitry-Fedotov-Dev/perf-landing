FROM caddy:2-alpine

# Caddy из образа несёт cap_net_bind_service, а no-new-privileges это запрещает.
# Копия без file capabilities, порт 3000 их не требует (так запускает cd).
RUN cp /usr/bin/caddy /usr/local/bin/caddy
ENV XDG_CONFIG_HOME=/tmp/config XDG_DATA_HOME=/tmp/data

COPY Caddyfile /etc/caddy/Caddyfile
COPY site/ /srv/

# Сборка падает, если в site/ остались незаполненные плейсхолдеры (__SITE_URL__ и т.п.)
RUN ! grep -rEn '__(SITE_URL|TELEGRAM|HABR)__' /srv \
    || (echo "Заполните плейсхолдеры: ./scripts/configure.sh" && exit 1)

RUN /usr/local/bin/caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile

USER 10001
EXPOSE 3000
CMD ["/usr/local/bin/caddy", "run", "--config", "/etc/caddy/Caddyfile", "--adapter", "caddyfile"]
