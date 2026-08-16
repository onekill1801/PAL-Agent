---
topic: Chuẩn MCP kết nối LLM với tool/data
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Tool_Calling]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**MCP (Model Context Protocol)** là một chuẩn mở (do Anthropic khởi xướng) định nghĩa cách một **host** (ứng dụng chứa LLM) nói chuyện với các nguồn tool/data bên ngoài. Bên trong host có một **MCP client**, client này kết nối tới một hoặc nhiều **MCP server** — mỗi server phơi ra tool/data của một hệ thống (DB, API, filesystem...). Ý tưởng cốt lõi: thay vì mỗi ứng dụng tự viết glue code riêng cho từng tool, ta phơi tool/data sau một **giao thức chung** để **tái dùng** giữa nhiều host.

MCP KHÔNG phải là một model, cũng KHÔNG thay thế [[Tool_Calling]]. Nó là **lớp giao vận + đóng gói**: server công bố danh mục **tools** (hàm gọi được), **resources** (dữ liệu đọc được) và **prompts** (mẫu dùng lại) theo schema chuẩn; client discover rồi surface chúng cho model. Nói cách khác, MCP chuẩn hoá *phía cung cấp tool*, còn quyết định *gọi tool nào* vẫn nằm ở phía model qua cơ chế tool calling.

```
Host (Claude Desktop, IDE...) ── MCP client ──> MCP server ──> DB / API / filesystem
        ▲ schema chuẩn (JSON-RPC)            (một server, nhiều host tái dùng)
```

Vì sao chuẩn hoá đáng giá: một MCP server (vd cho Postgres, GitHub) viết **một lần** dùng lại ở mọi host hỗ trợ MCP — giảm bùng nổ tổ hợp M host × N tool xuống còn M + N. Bản thân protocol dựa trên **JSON-RPC 2.0**; giao vận thường qua **stdio** (local) hoặc **HTTP** (remote, các bản mới dùng Streamable HTTP).

Cạm bẫy: chuẩn còn **mới**, độ chín của các server rất khác nhau. MCP **không tự lo bảo mật** — server chạm dữ liệu thật nên phải kiểm soát scope/permission, và cảnh giác [[Prompt_Injection]] từ nội dung mà tool trả về. Đừng nhầm "có MCP" với "an toàn": vẫn phải verify output như mọi tool call.
