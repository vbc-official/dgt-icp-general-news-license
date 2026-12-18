#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="088"
SKILL_SLUG="dgt-icp-general-news-license"
REPO_URL="https://github.com/vbc-official/dgt-icp-general-news-license.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hồ sơ pháp nhân & ngành nghề" "ĐKKD có ngành nghề phù hợp (cổng thông tin, thiết lập trang thông tin điện tử) hoặc quyết định thành lập tổ chức."
  printf '  - %s: %s\n' "Hồ sơ nhân sự chịu trách nhiệm" "Bằng đại học, sơ yếu lý lịch, hợp đồng lao động của người đứng đầu chịu trách nhiệm quản lý nội dung và bộ phận kỹ thuật."
  printf '  - %s: %s\n' "Tên miền & Hạ tầng máy chủ" "Xác nhận sở hữu tên miền .vn (hoặc tên miền quốc tế hợp lệ theo quy định) còn hạn tối thiểu 6 tháng, hợp đồng thuê máy chủ đặt tại Việt Nam."
  printf '  - %s: %s\n' "Văn bản chấp thuận nguồn tin" "Hợp đồng hoặc văn bản chấp thuận của các cơ quan báo chí cho phép trích dẫn lại tin, bài."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Đơn đề nghị cấp phép và Đề án thiết lập Trang thông tin điện tử tổng hợp theo NĐ 147/2024/NĐ-CP."
  printf '%s\n' "2. [ ] Bộ hồ sơ nhân sự (người chịu trách nhiệm nội dung + nhân sự kỹ thuật) kèm bằng cấp và hợp đồng lao động."
  printf '%s\n' "3. [ ] Bản sao thỏa thuận nguồn tin báo chí, xác nhận tên miền và hợp đồng thuê máy chủ tại Việt Nam."
  printf '%s\n' "4. [ ] Quy trình kiểm duyệt nội dung và hướng dẫn hiển thị thông tin giấy phép ở chân trang."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
