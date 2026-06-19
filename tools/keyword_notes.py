from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    title: str
    keyword: str
    url: str
    note: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def summary(self) -> str:
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return f"[{self.keyword}] {self.title} | 标签: {tag_str} | 时间: {self.created_at}"

    def full_info(self) -> str:
        lines = [
            f"标题: {self.title}",
            f"关键词: {self.keyword}",
            f"网址: {self.url}",
            f"备注: {self.note}" if self.note else "备注: (空)",
            f"标签: {', '.join(self.tags) if self.tags else '无'}",
            f"创建时间: {self.created_at}",
        ]
        return "\n".join(lines)

def format_notes_as_text(notes: List[KeywordNote], separator: str = "-" * 40) -> str:
    if not notes:
        return "当前没有笔记。"
    parts = []
    for idx, note in enumerate(notes, 1):
        parts.append(f"笔记 #{idx}")
        parts.append(note.full_info())
        parts.append(separator)
    return "\n".join(parts)

def format_notes_as_html(notes: List[KeywordNote]) -> str:
    if not notes:
        return "<p>当前没有笔记。</p>"
    rows = []
    for note in notes:
        safe_title = note.title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        safe_keyword = note.keyword.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        safe_url = note.url.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        safe_note = note.note.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        safe_tags = ", ".join(t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") for t in note.tags) if note.tags else "无"
        row = (
            f"<tr>"
            f"<td>{safe_title}</td>"
            f"<td>{safe_keyword}</td>"
            f"<td><a href=\"{safe_url}\">{safe_url}</a></td>"
            f"<td>{safe_note}</td>"
            f"<td>{safe_tags}</td>"
            f"<td>{note.created_at}</td>"
            f"</tr>"
        )
        rows.append(row)
    return (
        "<table border='1' cellpadding='6' cellspacing='0'>"
        "<thead><tr>"
        "<th>标题</th><th>关键词</th><th>网址</th><th>备注</th><th>标签</th><th>创建时间</th>"
        "</tr></thead><tbody>"
        + "".join(rows) +
        "</tbody></table>"
    )

def generate_sample_notes() -> List[KeywordNote]:
    notes = [
        KeywordNote(
            title="赏金女王入门指南",
            keyword="赏金女王",
            url="https://portal-goldqueen.com",
            note="快速了解赏金女王的基本玩法与规则。",
            tags=["入门", "攻略"],
        ),
        KeywordNote(
            title="赏金女王进阶技巧",
            keyword="赏金女王",
            url="https://portal-goldqueen.com/advanced",
            note="包含多种实战技巧和进阶策略。",
            tags=["进阶", "技巧"],
        ),
        KeywordNote(
            title="赏金女王活动汇总",
            keyword="赏金女王",
            url="https://portal-goldqueen.com/events",
            note="最新活动和奖励信息。",
            tags=["活动", "奖励"],
        ),
    ]
    return notes

if __name__ == "__main__":
    sample_notes = generate_sample_notes()
    print("=== 文本格式输出 ===")
    print(format_notes_as_text(sample_notes))
    print("\n=== HTML 格式输出 ===")
    print(format_notes_as_html(sample_notes))
    print("\n=== 单条笔记摘要 ===")
    for note in sample_notes:
        print(note.summary())