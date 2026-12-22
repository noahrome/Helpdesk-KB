#!/usr/bin/env bash
set -euo pipefail
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
site_dir="${repo_root}/publication/site"
ssh_target="${SGK_SSH_TARGET:-a25347@dtiappsintdev}"
ssh_key="${SGK_SSH_KEY:-/Users/e25347/.ssh/sgk_dtiappsintdev_ed25519}"
render_port="${SGK_RENDER_PORT:-5190}"
work_dir="$(mktemp -d /private/tmp/sgk-publish.XXXXXX)"
renderer_pid=''
cleanup(){ if [[ -n "${renderer_pid}" ]];then kill "${renderer_pid}" 2>/dev/null||true;fi;rm -rf "${work_dir}"; }
trap cleanup EXIT
cd "${repo_root}"
node publication/scripts/compile.mjs
cd "${site_dir}"
SGK_BASE_PATH=/SGK npm run build
node -e "const fs=require('fs');const p='dist/server/wrangler.json';const j=JSON.parse(fs.readFileSync(p));delete j.legacy_env;fs.writeFileSync(p,JSON.stringify(j));"
npm start -- --port "${render_port}" >"${work_dir}/renderer.log" 2>&1 & renderer_pid=$!
for _ in {1..30};do curl -fsS "http://127.0.0.1:${render_port}/" >/dev/null&&break;sleep 1;done
SGK_EXPORT_ORIGIN="http://127.0.0.1:${render_port}" node scripts/export-static.mjs
cp -R dist-static/. "${work_dir}/"
cp deploy/windows/web.config deploy/windows/ecosystem.config.cjs deploy/windows/feedback-server.cjs "${work_dir}/"
cd "${work_dir}"
zip -qr sgk-static-deploy.zip . -x sgk-static-deploy.zip
scp -i "${ssh_key}" -o BatchMode=yes -o IdentitiesOnly=yes sgk-static-deploy.zip "${ssh_target}:C:/Users/a25347/sgk-static-deploy.zip"
scp -i "${ssh_key}" -o BatchMode=yes -o IdentitiesOnly=yes "${site_dir}/deploy/windows/deploy.ps1" "${ssh_target}:C:/Users/a25347/deploy-sgk-static.ps1"
ssh -i "${ssh_key}" -o BatchMode=yes -o IdentitiesOnly=yes "${ssh_target}" powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File C:/Users/a25347/deploy-sgk-static.ps1
echo "SGK published to http://dtiappsintdev/SGK/"
