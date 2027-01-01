#!/bin/sh
# Собирает все страницы (ru + en) из scripts/gen_*.py и подставляет домен и контакты.
set -eu
cd "$(dirname "$0")/.."
for g in index index_en audit audit_en k6 k6_en sip sip_en monitoring monitoring_en scale scale_en sipp sipp_en pbx pbx_en case case_en; do
  python scripts/gen_$g.py site
done
SITE_URL=https://fedotov.openline.one TELEGRAM=how_many_roads HABR=fedotov-dev ./scripts/configure.sh
