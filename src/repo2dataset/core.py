import hashlib
import json
import os

TEXT_EXTENSIONS = {".py", ".js", ".ts", ".go", ".rs", ".java", ".c", ".h", ".cpp", ".cs", ".md", ".toml", ".yaml", ".yml"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", "target", ".venv", "venv", "__pycache__", "coverage"}


def iter_source_files(root):
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if os.path.splitext(name)[1].lower() in TEXT_EXTENSIONS:
                path = os.path.join(current, name)
                if os.path.islink(path) or not os.path.isfile(path):
                    continue
                yield os.path.relpath(path, root).replace(os.sep, "/"), path


def content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def truncate(text, max_chars=4000):
    return text if len(text) <= max_chars else text[:max_chars] + "\n...[truncated]"


def make_examples(root, max_examples=500, max_chars=4000):
    examples = []
    seen = set()
    for rel, path in iter_source_files(root):
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError:
            continue
        stripped = text.strip()
        if len(stripped) < 80:
            continue
        digest = content_hash(stripped)
        if digest in seen:
            continue
        seen.add(digest)
        kind = "documentation" if rel.lower().endswith((".md", ".txt")) else "code"
        instruction = "Explain the purpose, important behavior and edge cases of this {} file.".format(kind)
        examples.append({
            "instruction": instruction,
            "input": "Path: {}\n\n```\n{}\n```".format(rel, truncate(stripped, max_chars)),
            "output": "",
            "task_type": "explain-" + kind,
            "source_path": rel,
            "content_sha256": digest,
        })
        if len(examples) >= max_examples:
            break
    return examples


def write_jsonl(examples, path):
    with open(path, "w", encoding="utf-8") as handle:
        for example in examples:
            handle.write(json.dumps(example, ensure_ascii=False) + "\n")


def summarize(examples):
    by_type = {}
    for example in examples:
        by_type[example["task_type"]] = by_type.get(example["task_type"], 0) + 1
    return {"examples": len(examples), "by_type": by_type, "empty_outputs": sum(1 for x in examples if not x.get("output"))}
