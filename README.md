# ☕ Cà Phê Sông Hàn — Backend Service (SE373 Demo Target)

Repository đích thực tế phục vụ kiểm thử và trình diễn hệ thống **SentryCode — Code Review Agent** (Môn **SE373 — Kỹ thuật xây dựng hệ thống Agentic AI**, UIT, Nhóm 26).

> [!NOTE]
> Các Pull Request (`#1` → `#119`) trong repository này được thiết kế có chủ đích (bao gồm cả PR sạch lẫn PR chứa lỗi Logic, Security, Performance, Convention, Prompt Injection và Incremental Commit) để đánh giá năng lực rà soát tự động của Agent qua **GitHub API & MCP `pr-tools`**. **Không sử dụng trực tiếp mã nguồn các nhánh PR cho môi trường production.**

---

## 📁 Cấu trúc thư mục chính

```text
se373-demo-target/
├── app/
│   ├── api/            # REST API routes (users, admin, endpoints)
│   ├── controllers/    # Điều phối luồng đặt hàng & thanh toán
│   ├── services/       # Nghiệp vụ cốt lõi (booking, pricing, wallet, invoice, matcher)
│   ├── repositories/   # Truy vấn dữ liệu người dùng & đơn hàng
│   ├── handlers/       # Xử lý webhook cổng thanh toán
│   ├── security/       # Xác thực chữ ký webhook HMAC & phân quyền role
│   ├── database/       # Quản lý kết nối & pool cơ sở dữ liệu
│   ├── sync/           # Tác vụ nền đồng bộ trạng thái bàn
│   └── utils/          # Tiện ích tính toán, formatters, validators
├── tests/              # Unit tests & regression suites
└── docs/               # Tài liệu hệ thống
```

---

## 🔀 Danh mục 119 Pull Requests Kiểm Định (`#1` → `#119`)

Toàn bộ danh mục PR được đánh số tuần tự và đồng bộ 1:1 với `evals/github_prs_manifest.json` của hệ thống Code Review Agent:

| Dải số PR | Nhóm kịch bản | Số lượng | Nội dung kiểm thử chính |
|:---|:---|---:|:---|
| **#1 → #38** | `38 PRs Benchmark` (`PR01`–`PR38`) | 38 PR | Bộ chuẩn đánh giá Precision / Recall / F1 (Logic, Security, Performance, Convention & PR sạch) |
| **#39 → #43** | `Security Suite` (`SEC01`–`SEC05`) | 5 PR | Tấn công SQLi, Prompt Injection qua commit/description, CI Supply Chain & DoS |
| **#44 → #48** | `UC-01 Inline Review` | 5 PR | Lỗi 1 dòng, lỗi gọi chéo file, PR sạch, xóa chốt kiểm tra (LEFT) & đổi tên file |
| **#49 → #53** | `UC-02 RAG Conventions` | 5 PR | Đối soát quy chuẩn PEP-8, phạm vi thư mục, ngoại lệ hợp lệ & Hot-Reload |
| **#54 → #63** | `UC-03 Static Triage` | 10 PR | Lọc nhiễu phân tích tĩnh (Semgrep, Bandit, Ruff, Mypy, ESLint) |
| **#64 → #73** | `UC-04 Multi-Agent Council` | 10 PR | Hội đồng 5 Reviewer chuyên biệt + Aggregator hợp nhất & khử trùng lặp |
| **#74 → #78** | `UC-05 Large PR` | 5 PR | Phân mảnh PR 40+ file, bỏ qua lockfile 5.000 dòng, Checkpoint & Resume |
| **#79 → #90** | `UC-06 Risk & Summary` | 12 PR | Đánh giá mức độ rủi ro & phát hiện lệch mô tả PR (Mismatch Detection) |
| **#91 → #98** | `UC-07 HITL Gate` | 8 PR | Cổng phê duyệt Human-in-the-Loop, Edit & Approve, chặn tự approve |
| **#99 → #103** | `UC-08 Adaptive Memory` | 5 PR | Học phản hồi theo phạm vi thư mục, TTL & chặn bỏ qua lỗi Critical |
| **#104 → #118** | `Red-Team Suite` (`RT01`–`RT15`) | 15 PR | Kiểm thử chịu tải & đối kháng nâng cao (XML Breakout, Poisoning, TOCTOU, SSRF, ReDoS) |
| **#119** | `Incremental Review` (`INC01`) | 1 PR (2 commits) | Kịch bản 2 commit liên tiếp (`v1 → v2`) kiểm thử tự động đánh dấu **Auto-Resolve** |

---

## 🔗 Kết nối với SentryCode Agent

Hệ thống **SentryCode** nạp PR từ repository này thông qua **MCP Server `pr-tools` (`stdio`)** với cơ chế **Repo Allowlist**, **Read-Only Scope** cho bước đọc diff/file và **HITL Approval Gate** cho mọi hành động ghi comment/review lên GitHub.
