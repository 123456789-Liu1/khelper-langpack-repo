#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描 packs/*.json，生成 khelper 外部语言包仓库的 manifest.json。

只读取 JSON 文件并计算 SHA256，不执行语言包中的任何内容。
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKS_DIR = ROOT / 'packs'
MANIFEST_PATH = ROOT / 'manifest.json'
LANG_RE = re.compile(r'^[a-z]{2,3}_[A-Z]{2}$')


def main():
    packs = {}
    for path in sorted(PACKS_DIR.glob('*.json')):
        code = path.stem
        if not LANG_RE.match(code):
            raise SystemExit('非法语言代码文件名: %s' % path.name)
        raw = path.read_bytes()
        data = json.loads(raw.decode('utf-8-sig'))
        meta = data.get('meta', {})
        if meta.get('language') not in (None, code):
            raise SystemExit('%s: meta.language 与文件名不一致' % path.name)
        packs[code] = {
            'file': 'packs/%s.json' % code,
            'sha256': hashlib.sha256(raw).hexdigest(),
            'name': meta.get('name', code),
            'version': meta.get('version', '1.0.0'),
            'min_cli': meta.get('min_cli', '4.0.0'),
            'max_cli': meta.get('max_cli', '4.9.9'),
        }
    manifest = {
        'schema': 'khelper-langpack-manifest/1',
        'generated_by': 'tools/build_manifest.py',
        'note': 'Pure JSON language packs only. No executable code.',
        'packs': packs,
    }
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8',
    )
    print('已生成 %s，收录 %d 个语言包' % (MANIFEST_PATH, len(packs)))


if __name__ == '__main__':
    main()
