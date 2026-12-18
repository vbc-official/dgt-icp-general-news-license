#!/usr/bin/env python3
"""Python runner and input validator for dgt-icp-general-news-license."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "088",
  "slug": "dgt-icp-general-news-license",
  "title": "Thủ tục xin Giấy phép Trang thông tin điện tử tổng hợp (ICP)",
  "description": "Hướng dẫn chuẩn bị điều kiện nhân sự, hạ tầng kỹ thuật, thỏa thuận nguồn tin và lập hồ sơ xin cấp Giấy phép thiết lập Trang thông tin điện tử tổng hợp (ICP) tại Sở Thông tin và Truyền thông / cơ quan có thẩm quyền.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Hồ sơ pháp nhân & ngành nghề",
      "detail": "ĐKKD có ngành nghề phù hợp (cổng thông tin, thiết lập trang thông tin điện tử) hoặc quyết định thành lập tổ chức."
    },
    {
      "field": "Hồ sơ nhân sự chịu trách nhiệm",
      "detail": "Bằng đại học, sơ yếu lý lịch, hợp đồng lao động của người đứng đầu chịu trách nhiệm quản lý nội dung và bộ phận kỹ thuật."
    },
    {
      "field": "Tên miền & Hạ tầng máy chủ",
      "detail": "Xác nhận sở hữu tên miền .vn (hoặc tên miền quốc tế hợp lệ theo quy định) còn hạn tối thiểu 6 tháng, hợp đồng thuê máy chủ đặt tại Việt Nam."
    },
    {
      "field": "Văn bản chấp thuận nguồn tin",
      "detail": "Hợp đồng hoặc văn bản chấp thuận của các cơ quan báo chí cho phép trích dẫn lại tin, bài."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện chủ thể, tên miền và nhân sự",
      "actions": [
        "Kiểm tra ĐKKD đã có ngành nghề cổng thông tin/trang thông tin điện tử tổng hợp; tên miền không gây nhầm lẫn với cơ quan báo chí.",
        "Chuẩn bị hồ sơ người chịu trách nhiệm quản lý nội dung (tốt nghiệp đại học trở lên, thường trú tại Việt Nam) và nhân sự kỹ thuật."
      ]
    },
    {
      "stepTitle": "Ký kết thỏa thuận nguồn tin và thiết lập kỹ thuật",
      "actions": [
        "Ký văn bản thỏa thuận cung cấp/trích dẫn nguồn tin với các cơ quan báo chí hợp pháp.",
        "Đảm bảo hệ thống đặt tại Việt Nam, có cơ chế lưu trữ thông tin đã đăng tải tối thiểu 90 ngày và lọc từ khóa vi phạm."
      ]
    },
    {
      "stepTitle": "Soạn thảo Đề án hoạt động và Quy trình quản lý thông tin",
      "actions": [
        "Soạn Đơn đề nghị cấp phép và Đề án thiết lập Trang thông tin điện tử tổng hợp theo mẫu NĐ 147/2024/NĐ-CP.",
        "Trình bày rõ quy trình kiểm duyệt tin trước khi đăng, cách trích dẫn nguyên văn kèm đường dẫn nguồn gốc và thời gian cập nhật tin."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ tại cơ quan quản lý và thẩm định thực tế",
      "actions": [
        "Nộp bộ hồ sơ qua Cổng dịch vụ công hoặc trực tiếp tại Sở Thông tin và Truyền thông (Sở KH&CN/cơ quan tiếp nhận theo phân cấp địa phương).",
        "Phối hợp kiểm tra giao diện chạy thử (demo) đáp ứng đầy đủ thông tin chân trang và trích dẫn nguồn chuẩn."
      ]
    },
    {
      "stepTitle": "Nhận Giấy phép ICP và thực hiện chế độ hậu kiểm",
      "actions": [
        "Hiển thị số Giấy phép, ngày cấp, cơ quan cấp và tên người chịu trách nhiệm nội dung ở chân trang website.",
        "Tuyệt đối không tự sản xuất tin bài báo chí, không mở mục bình luận tự do nếu không có giấy phép mạng xã hội."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc trích dẫn ICP: Chỉ được dẫn lại nguyên văn, chính xác thông tin từ nguồn báo chí đã có thỏa thuận; không được tự viết bài phóng sự/điều tra như báo chí.",
    "Quy tắc lưu trữ: Hệ thống kỹ thuật phải lưu trữ toàn bộ nội dung thông tin tổng hợp đã đăng tải tối thiểu 90 ngày.",
    "Quy tắc tên miền: Tên miền phải có thời hạn sử dụng còn lại tối thiểu 06 tháng tại thời điểm đề nghị cấp phép."
  ],
  "pitfalls": [
    "Nhầm lẫn giữa Trang thông tin điện tử nội bộ (chỉ giới thiệu công ty, bán hàng - không cần giấy phép ICP) với Trang tổng hợp tin tức từ nhiều báo (bắt buộc có ICP).",
    "Mở tính năng cho người dùng đăng bài, bình luận trao đổi tự do trên trang ICP khi chưa xin Giấy phép Mạng xã hội.",
    "Không có văn bản chấp thuận bằng giấy/hợp đồng của cơ quan báo chí nguồn dẫn đến bị từ chối hồ sơ."
  ],
  "checklist": [
    "Đơn đề nghị cấp phép và Đề án thiết lập Trang thông tin điện tử tổng hợp theo NĐ 147/2024/NĐ-CP.",
    "Bộ hồ sơ nhân sự (người chịu trách nhiệm nội dung + nhân sự kỹ thuật) kèm bằng cấp và hợp đồng lao động.",
    "Bản sao thỏa thuận nguồn tin báo chí, xác nhận tên miền và hợp đồng thuê máy chủ tại Việt Nam.",
    "Quy trình kiểm duyệt nội dung và hướng dẫn hiển thị thông tin giấy phép ở chân trang."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
