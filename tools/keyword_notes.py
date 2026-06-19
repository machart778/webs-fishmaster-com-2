from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    note: str
    source_url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    updated_at: Optional[str] = None

    def update_note(self, new_note: str) -> None:
        self.note = new_note
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def to_dict(self) -> dict:
        return {
            "keyword": self.keyword,
            "note": self.note,
            "source_url": self.source_url,
            "tags": self.tags,
            "created_at": self.created_at,
            "updated_at": self.updated_at if self.updated_at else ""
        }


@dataclass
class NoteCollection:
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> Optional[KeywordNote]:
        for note in self.notes:
            if note.keyword == keyword:
                return note
        return None

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [note for note in self.notes if tag in note.tags]

    def remove_note(self, keyword: str) -> bool:
        initial_len = len(self.notes)
        self.notes = [note for note in self.notes if note.keyword != keyword]
        return len(self.notes) < initial_len

    def count(self) -> int:
        return len(self.notes)

    def all_keywords(self) -> List[str]:
        return [note.keyword for note in self.notes]


def format_note_single(note: KeywordNote) -> str:
    lines = []
    lines.append(f"关键词：{note.keyword}")
    lines.append(f"笔记：{note.note}")
    if note.source_url:
        lines.append(f"来源：{note.source_url}")
    if note.tags:
        tags_str = "，".join(note.tags)
        lines.append(f"标签：{tags_str}")
    lines.append(f"创建时间：{note.created_at}")
    if note.updated_at:
        lines.append(f"更新时间：{note.updated_at}")
    lines.append("---")
    return "\n".join(lines)


def format_notes_summary(collection: NoteCollection) -> str:
    count = collection.count()
    if count == 0:
        return "暂无关键词笔记。"
    keywords = collection.all_keywords()
    header = f"共 {count} 条关键词笔记："
    items = "\n".join(f"  {i+1}. {kw}" for i, kw in enumerate(keywords))
    return f"{header}\n{items}"


def demo_usage() -> None:
    collection = NoteCollection()

    note1 = KeywordNote(
        keyword="捕鱼达人",
        note="这是一款经典的街机风格捕鱼游戏，玩家通过射击捕获鱼类获得分数。",
        source_url="https://webs-fishmaster.com",
        tags=["游戏", "街机", "休闲"]
    )
    collection.add_note(note1)

    note2 = KeywordNote(
        keyword="深海寻宝",
        note="在深海中探索宝藏，躲避障碍物，收集金币和道具。",
        tags=["游戏", "冒险"]
    )
    collection.add_note(note2)

    note3 = KeywordNote(
        keyword="渔夫传说",
        note="扮演渔夫在各大海域钓鱼，解锁稀有鱼类和装备。",
        source_url="https://webs-fishmaster.com",
        tags=["模拟", "收集"]
    )
    collection.add_note(note3)

    print(format_notes_summary(collection))
    print()

    for note in collection.notes:
        print(format_note_single(note))

    print("按标签 '游戏' 筛选：")
    game_notes = collection.find_by_tag("游戏")
    for gn in game_notes:
        print(f"  - {gn.keyword}")

    print(f"\n查找关键词 '捕鱼达人'：")
    target = collection.find_by_keyword("捕鱼达人")
    if target:
        print(f"  找到：{target.note[:20]}...")

    print(f"\n总笔记数：{collection.count()}")
    print(f"所有关键词：{', '.join(collection.all_keywords())}")


if __name__ == "__main__":
    demo_usage()