#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
