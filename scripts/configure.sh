#!/bin/sh
# Подставляет домен, Telegram и ник на Хабре во все файлы site/.
# Пример:
#   SITE_URL=https://perf.example.com TELEGRAM=my_tg HABR=my_habr ./scripts/configure.sh
set -eu

: "${SITE_URL:?укажите SITE_URL, например https://perf.example.com}"
: "${TELEGRAM:?укажите TELEGRAM — username без @}"
: "${HABR:?укажите HABR — ник на Хабре}"

SITE_URL=${SITE_URL%/}
TELEGRAM=${TELEGRAM#@}
cd "$(dirname "$0")/../site"

grep -rlE '__(SITE_URL|TELEGRAM|HABR)__' . | while read -r f; do
  sed -i \
    -e "s#__SITE_URL__#${SITE_URL}#g" \
    -e "s#__TELEGRAM__#${TELEGRAM}#g" \
    -e "s#__HABR__#${HABR}#g" \
    "$f"
  echo "updated: $f"
done

if grep -rnE '__(SITE_URL|TELEGRAM|HABR)__' .; then
  echo "остались незаполненные плейсхолдеры" >&2
  exit 1
fi
echo "готово"
