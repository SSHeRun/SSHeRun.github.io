#!/usr/bin/env python3
"""Fetch Pexels photos and insert inline images into blog posts."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOG_DIR = ROOT / "src" / "content" / "blog"
ASSETS = ROOT / "src" / "assets"
ENV_FILE = Path("/Users/ssherun/.openclaw/workspace/.env.local")

POSTS: dict[str, dict] = {
    "reddit-service-recession": {
        "queries": [
            "elementary school cafeteria lunch trays window light",
            "empty restaurant dining room night booths",
            "car dealership parking lot rows unsold",
            "food bank volunteers packing grocery boxes",
        ],
        "zh": [
            "午餐还在打，账户已经红了",
            "灯还开着，座位空了",
            "车停在场里，一时卖不掉",
            "应急箱先装上",
        ],
        "en": [
            "Lunch is still served. The accounts are already red.",
            "The lights are on. The seats are empty.",
            "The cars sit on the lot.",
            "The emergency boxes get packed first.",
        ],
    },
    "future-may-actually-be-unsafe": {
        "queries": [
            "rainy apartment doorway plastic storage bin bottled water flashlight",
            "gated estate trees dusk bay area no people",
            "kitchen table paper contact list flashlight radio",
            "high rise stairwell emergency light concrete",
        ],
        "zh": [
            "门口那只箱子，比院子先用得上",
            "中介卖的是大院，标题写成了地堡",
            "电话写在纸上，手机没电也还在",
            "楼梯间的灯还亮着",
        ],
        "en": [
            "The bin by the door is useful before any estate is.",
            "The agent sold a compound. The headline wrote a bunker.",
            "The numbers are on paper. They survive a dead phone.",
            "The stairwell light is still on.",
        ],
    },
    "reddit-machines-have-no-rights": {
        "queries": [
            "empty courtroom wooden bench tall window afternoon",
            "dark server room aisle amber indicator lights",
            "workshop robot mannequin film prop warm light",
            "hands signing paper contract desk lamp close",
        ],
        "zh": [
            "听证席空着，机柜在后墙",
            "口号在楼上，原话在楼下",
            "知觉还是一道没人跑过的检验",
            "账要留在造它的人身上",
        ],
        "en": [
            "The bench is empty. The racks are in the back.",
            "The slogan is on top. The quote is underneath.",
            "Sentience is a test nobody here ran.",
            "The bill stays with the people who built it.",
        ],
    },
    "v2ex-mocked-ai-video-editing": {
        "queries": [
            "video editing computer monitor night desk",
            "travel camera mountain trail backpack",
            "programmer laptop coding night",
            "empty modern office sunset glass",
        ],
        "zh": [
            "时间线还在，手可以先放下",
            "五个小时的素材，不是一段文稿",
            "写代码才把额度烧穿",
            "剪映打过 Adobe，现在两家一起被问",
        ],
        "en": [
            "The timeline is still there. The hands can stop.",
            "Five hours of footage is not a script.",
            "Code is what burns the quota.",
            "CapCut beat Adobe. Now both are being asked.",
        ],
    },
    "v2ex-ai-equalizer-or-power": {
        "queries": [
            "data center server aisle cold blue light",
            "person alone laptop small apartment night lamp",
            "industrial robot arm factory floor few workers",
            "empty highway dusk public infrastructure",
        ],
        "zh": [
            "机房在少数人手里",
            "同一张桌子，限额不一样",
            "顶端不再需要那么多人",
            "有人希望它变成公路",
        ],
        "en": [
            "The machine room stays with a few",
            "Same desk, different quota",
            "The top stops needing so many people",
            "Some of them want a highway",
        ],
    },
    "v2ex-closed-source-future": {
        "queries": [
            "craftsman repairing vintage machine workshop warm light",
            "smartphone on desk server room lights doorway",
            "small neighborhood shop morning regular customers",
            "programmer two monitors messy windows hesitation",
        ],
        "zh": [
            "维护还在，复制品堆到门口",
            "客户端裂了，服务器还在里屋",
            "招牌比功能难抄",
            "一天一个版本，他不敢点更新",
        ],
        "en": [
            "The maintained machine, copies by the door",
            "The client cracks. The server stays in the back",
            "A sign is harder to copy than a feature",
            "A new build every day, and he will not update",
        ],
    },
    "blog-checkup-after-106-posts": {
        "queries": ["analytics dashboard laptop desk", "person reading book cozy library"],
        "zh": ["给博客做体检：先看数据", "读者从哪里开始读"],
        "en": ["A blog checkup starts with the data", "Where readers start"],
    },
    "deepseek-engram-conditional-memory": {
        "queries": ["neural network architecture abstract", "computer memory chip technology"],
        "zh": ["MoE 与条件记忆架构", "N-gram 查表与稀疏计算"],
        "en": ["MoE and conditional memory architecture", "N-gram lookup and sparse compute"],
    },
    "whatnot-cpo-regrets-pm-exists": {
        "queries": ["startup team meeting office", "engineer working laptop focused"],
        "zh": ["产品编制与团队结构", "资深 IC 直接对接工程"],
        "en": ["Product org structure debate", "Senior IC working with engineers"],
    },
    "gpt-56-saul-agent-startup-experiment": {
        "queries": ["artificial intelligence robot office", "empty revenue chart startup"],
        "zh": ["AI Agent 24 小时创业实验", "营收为零的仪表盘"],
        "en": ["AI agent startup experiment", "Empty revenue dashboard"],
    },
    "cloudflare-workers-access-vibe-coded-apps": {
        "queries": ["cyber security lock digital", "cloud server network edge"],
        "zh": ["内部应用一键加锁", "边缘 Worker 与身份验证"],
        "en": ["Locking internal apps", "Edge workers and identity"],
    },
    "stack-overflow-ai-context-architecture-build-buy": {
        "queries": ["software architecture diagram", "business decision fork road"],
        "zh": ["Agent 上下文护栏架构", "自建与采购的分岔路"],
        "en": ["Agent context guardrails", "Build vs buy crossroads"],
    },
    "ezindie-weekly-153-aceternity-ui-80k-mrr": {
        "queries": ["ui design components screen", "product hunt launch celebration"],
        "zh": ["独立开发者组件库起量", "Product Hunt 发布起量"],
        "en": ["Indie UI component library growth", "Product Hunt launch momentum"],
    },
    "nie-grassroots-logic-skill": {
        "queries": ["china city map aerial", "government policy documents desk"],
        "zh": ["基层治理框架分析", "县域决策与政策脉络"],
        "en": ["Grassroots governance framework", "County-level policy decisions"],
    },
    "kdc-knowledge-engineering-not-files": {
        "queries": ["outdated documents stack office", "knowledge graph data network"],
        "zh": ["旧版政策文档堆叠", "知识版本与治理"],
        "en": ["Stack of outdated policy docs", "Knowledge versioning and governance"],
    },
    "ringcentral-ai-native-challenge": {
        "queries": ["corporate hackathon team collaboration", "employee using ai laptop"],
        "zh": ["全员 AI 创新挑战", "非技术岗也在交付软件"],
        "en": ["Company-wide AI challenge", "Non-engineers shipping software"],
    },
    "nvidia-risky-business-ai-funding": {
        "queries": ["stock market finance chart", "data center gpu servers"],
        "zh": ["AI 基建资本堆叠", "债务与股权融资链条"],
        "en": ["AI infrastructure capital stack", "Debt and equity funding chain"],
    },
    "openai-daybreak-gpt-56-cyber-defense": {
        "queries": ["cybersecurity operations center", "hacker defense shield digital"],
        "zh": ["网络安全攻防演练", "防御窗口正在收窄"],
        "en": ["Cyber defense operations", "Narrowing defense window"],
    },
    "redis-monitoring-latency-ai-networks": {
        "queries": ["server monitoring dashboard dark", "network latency graph screen"],
        "zh": ["监控正常但答案变差", "延迟曲线与尾延迟"],
        "en": ["Monitoring looks fine but answers degrade", "Latency curves and tail latency"],
    },
    "lenny-founder-archetypes-comms-strategy": {
        "queries": ["founder talking customer coffee", "three paths crossroads startup"],
        "zh": ["创始人与用户对谈", "三种传播原型分岔"],
        "en": ["Founder talking with users", "Three founder archetype paths"],
    },
    "v2ex-single-women-after-55": {
        "queries": [
            "older woman train window travel landscape",
            "sunlit apartment morning tea quiet",
            "senior community garden walking path",
            "friends playing cards outdoor cafe",
        ],
        "zh": ["窗外是还走得动的日子", "一个人的桌子", "照护要有下一档", "牌局比婚书具体"],
        "en": ["A window still means travel", "A table set for one", "Care needs a next step", "A card game is more concrete than a marriage license"],
    },
    "v2ex-ai-not-equal": {
        "queries": [
            "two computer workstations office night",
            "software architecture whiteboard meeting",
            "credit card laptop night desk",
            "messy prototype electronics workbench",
        ],
        "zh": ["两边工位并不一样", "架构还在白板上", "套餐和信用卡", "能跑起来的玩具"],
        "en": ["Two desks in one office", "Architecture still on the board", "The plan and the card", "A prototype on the bench"],
    },
    "v2ex-teach-kids-coding": {
        "queries": [
            "parent and child building small robot kit desk lamp",
            "children robotics workshop hands on learning",
            "elementary classroom tablets group activity",
            "electronics workbench soldering learning components",
        ],
        "zh": ["兴趣来了，桌上才有东西", "动手比语法先到", "能拿到班上的小工具", "古法那条路很费爹"],
        "en": ["Something lands on the desk after the kid asks", "Making comes before syntax", "A small tool the class can use", "The old route costs the parent"],
    },
}

INLINE_REF_RE = re.compile(r"!\[([^\]]*)\]\(\.\./\.\./assets/(inline-[^)]+\.jpg)\)")


def parse_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    _, raw, _ = text.split("---", 2)
    data: dict[str, object] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("'\"")
    tags_match = re.search(r"tags:\s*\[(.*?)\]", raw, re.S)
    if tags_match:
        data["tags"] = [item.strip().strip("'\"") for item in tags_match.group(1).split(",") if item.strip()]
    else:
        data["tags"] = []
    return data


def infer_queries(slug: str, meta: dict[str, object]) -> list[str]:
    tags = meta.get("tags") or []
    tag_part = " ".join(str(t) for t in tags[:2])
    slug_words = slug.replace("-", " ")
    if tag_part:
        return [f"{tag_part} technology abstract", f"{tag_part} workspace concept"]
    return [f"{slug_words} technology", f"{slug_words} abstract concept"]


def infer_captions(slug: str, lang: str, meta: dict[str, object]) -> list[str]:
    path = BLOG_DIR / (f"{slug}.en.md" if lang == "en" else f"{slug}.md")
    if path.exists():
        text = path.read_text(encoding="utf-8")
        refs = [m.group(1) for m in INLINE_REF_RE.finditer(text) if f"inline-{slug}-" in m.group(2)]
        if len(refs) >= 2:
            return refs[:2]
    title = str(meta.get("title") or slug)
    if lang == "en":
        return [f"{title} — overview", f"{title} — detail"]
    return [f"{title}概览", f"{title}细节"]


def resolve_meta(slug: str) -> dict[str, object]:
    if slug in POSTS:
        return POSTS[slug]
    zh_path = BLOG_DIR / f"{slug}.md"
    if not zh_path.exists():
        raise SystemExit(f"missing post: {slug}.md")
    meta = parse_frontmatter(zh_path)
    queries = infer_queries(slug, meta)
    return {
        "queries": queries,
        "zh": infer_captions(slug, "zh", meta),
        "en": infer_captions(slug, "en", meta),
    }


def missing_inline_files(slug: str) -> list[Path]:
    missing: list[Path] = []
    for path in (BLOG_DIR / f"{slug}.md", BLOG_DIR / f"{slug}.en.md"):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for match in INLINE_REF_RE.finditer(text):
            asset = ASSETS / Path(match.group(2)).name
            if not asset.exists() or asset.stat().st_size < 10_000:
                if asset not in missing:
                    missing.append(asset)
    return missing


def discover_slugs_with_missing_assets() -> list[str]:
    slugs: set[str] = set()
    for md in BLOG_DIR.glob("*.md"):
        slug = md.name.replace(".en.md", "").replace(".md", "")
        if missing_inline_files(slug):
            slugs.add(slug)
    return sorted(slugs)


def load_pexels_key() -> str:
    if not ENV_FILE.exists():
        raise SystemExit(f"missing env file: {ENV_FILE}")
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("PEXELS_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("PEXELS_API_KEY not found")


def pexels_search(api_key: str, query: str, page: int = 1) -> dict:
    url = "https://api.pexels.com/v1/search?" + urllib.parse.urlencode(
        {"query": query, "per_page": 15, "page": page, "orientation": "landscape"}
    )
    req = urllib.request.Request(
        url,
        headers={"Authorization": api_key, "User-Agent": "SSHeRun-blog/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "SSHeRun-blog/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    dest.write_bytes(data)


def pick_photo(api_key: str, query: str, used_ids: set[int]) -> tuple[int, str]:
    for page in (1, 2, 3):
        payload = pexels_search(api_key, query, page=page)
        for photo in payload.get("photos", []):
            pid = int(photo["id"])
            if pid in used_ids:
                continue
            src = photo.get("src", {})
            url = src.get("large2x") or src.get("large") or src.get("original")
            if url:
                used_ids.add(pid)
                return pid, url
    raise RuntimeError(f"no photo found for query: {query}")


def section_positions(text: str) -> list[tuple[int, str]]:
    positions: list[tuple[int, str]] = []
    for match in re.finditer(r"^## .+$", text, flags=re.M):
        positions.append((match.start(), match.group(0)))
    return positions


def insert_images(text: str, slug: str, captions: list[str]) -> str:
    if "inline-" in text:
        return text

    positions = section_positions(text)
    if len(positions) < 2:
        # fallback: after frontmatter and near end
        parts = text.split("---", 2)
        if len(parts) < 3:
            return text
        body = parts[2]
        img1 = f"\n\n![{captions[0]}](../../assets/inline-{slug}-01.jpg)\n"
        img2 = f"\n\n![{captions[1]}](../../assets/inline-{slug}-02.jpg)\n"
        return "---".join(parts[:2]) + body[:200] + img1 + body[200 : len(body) // 2] + img2 + body[len(body) // 2 :]

    # image 1 after first ## heading line
    p1_start, p1_line = positions[0]
    p1_end = text.find("\n", p1_start)
    insert1 = p1_end + 1
    img1 = f"\n![{captions[0]}](../../assets/inline-{slug}-01.jpg)\n"

    # image 2 after mid ## heading (prefer ~halfway through sections)
    mid_idx = min(len(positions) - 1, max(1, len(positions) // 2))
    p2_start, _ = positions[mid_idx]
    p2_end = text.find("\n", p2_start)
    insert2 = p2_end + 1
    img2 = f"\n![{captions[1]}](../../assets/inline-{slug}-02.jpg)\n"

    # apply from back to front
    out = text
    out = out[:insert2] + img2 + out[insert2:]
  # recompute insert1 because length changed - actually insert2 > insert1 always if mid_idx >= 1
    out = out[:insert1] + img1 + out[insert1:]
    return out


def process_slug(api_key: str, slug: str, used_ids: set[int], dry_run: bool = False) -> None:
    meta = resolve_meta(slug)
    for idx, query in enumerate(meta["queries"], start=1):
        dest = ASSETS / f"inline-{slug}-0{idx}.jpg"
        if dest.exists() and dest.stat().st_size > 10000:
            print(f"skip existing {dest.name}")
            continue
        pid, url = pick_photo(api_key, query, used_ids)
        print(f"fetch {dest.name} <- pexels:{pid} ({query})")
        if not dry_run:
            download(url, dest)

    zh_path = BLOG_DIR / f"{slug}.md"
    en_path = BLOG_DIR / f"{slug}.en.md"
    for path, lang in ((zh_path, "zh"), (en_path, "en")):
        if not path.exists():
            print(f"warn: missing {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        if "inline-" in text:
            continue
        updated = insert_images(text, slug, meta[lang])
        if updated != text:
            print(f"update {path.name}")
            if not dry_run:
                path.write_text(updated, encoding="utf-8")


def main() -> None:
    dry_run = "--dry-run" in sys.argv
    discover = "--discover" in sys.argv
    slugs = [s for s in sys.argv[1:] if not s.startswith("-")]

    if discover:
        found = discover_slugs_with_missing_assets()
        if not found:
            print("no missing inline assets")
            return
        for slug in found:
            print(slug, "->", ", ".join(p.name for p in missing_inline_files(slug)))
        return

    if not slugs:
        slugs = discover_slugs_with_missing_assets() or list(POSTS.keys())

    api_key = load_pexels_key()
    used_ids: set[int] = set()
    for slug in slugs:
        process_slug(api_key, slug, used_ids, dry_run=dry_run)

    print("done")


if __name__ == "__main__":
    main()
