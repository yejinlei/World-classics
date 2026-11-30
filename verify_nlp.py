import asyncio, json, sys
from playwright.async_api import async_playwright

URL = "http://127.0.0.1:8932/index.html?tab=reader&book=CL_001"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width":1400,"height":900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
        await page.goto(URL, wait_until="networkidle", timeout=30000)
        await page.wait_for_timeout(2500)

        # 1. 检查 nlp 是否加载
        nlp_ok = await page.evaluate("() => typeof window.nlp === 'function'")
        print("NLP loaded:", nlp_ok)

        # 2. 切换到英文纯读模式（确保 ann-word 由 annotateEnglish 渲染）
        try:
            mode = page.locator("#btn-mode-en")
            await mode.wait_for(timeout=5000)
            await mode.click()
            await page.wait_for_timeout(800)
        except Exception as e:
            print("MODE_ERR", e)

        # 2b. 启用标注
        try:
            btn = page.locator("#btn-annotation-panel")
            await btn.wait_for(timeout=5000)
            await btn.click()
            await page.wait_for_timeout(800)
        except Exception as e:
            print("BTN_ERR", e)

        # 3. 检查英文块与 ann-word
        ann_count = await page.evaluate("() => document.querySelectorAll('.ann-word').length")
        print("ann-word count:", ann_count)

        # 4. 词性分布
        pos_vals = await page.evaluate("() => {const s=document.querySelectorAll('.ann-word'); const o={}; s.forEach(x=>{const p=x.getAttribute('data-pos'); if(p)o[p]=(o[p]||0)+1}); return o;}")
        print("pos distribution:", json.dumps(pos_vals, ensure_ascii=False))

        # 5. 时态分布
        tense_vals = await page.evaluate("() => {const s=document.querySelectorAll('.ann-word'); const o={}; s.forEach(x=>{const t=x.getAttribute('data-tense'); if(t)o[t]=(o[t]||0)+1}); return o;}")
        print("tense distribution:", json.dumps(tense_vals, ensure_ascii=False))

        # 6. 划词触发气泡：选第一个 ann-word，构造真实选区 + mouseup 到其所在 <p>
        try:
            await page.evaluate("""() => {
                const w = document.querySelector('.ann-word');
                if (!w) return 'no ann-word';
                const block = w.closest('[data-en-annotatable]');
                if (!block) return 'no block';
                // 选中该词
                const range = document.createRange();
                range.selectNodeContents(w);
                const sel = window.getSelection();
                sel.removeAllRanges();
                sel.addRange(range);
                const r = range.getBoundingClientRect();
                const ev = new MouseEvent('mouseup', {bubbles:true, cancelable:true, clientX:r.left+5, clientY:r.top+2, view:window});
                block.dispatchEvent(ev);
            }""")
            await page.wait_for_timeout(800)
        except Exception as e:
            print("SELECT_ERR", e)

        # 7. 气泡是否出现 + 内容
        bubble = await page.evaluate("""() => {
            const b = document.getElementById('annotation-bubble');
            if (!b) return null;
            const style = window.getComputedStyle(b);
            return {
                visible: style.display !== 'none',
                text: b.innerText.slice(0, 600),
                posTags: b.querySelectorAll('.b-pos-tag').length,
                tokens: b.querySelectorAll('.b-token').length,
                roleGroups: b.querySelectorAll('.b-role-group.has-role').length,
                roleBars: b.querySelectorAll('.b-role-bar').length,
                segs: b.querySelectorAll('.s-seg').length,
                hasTense: /完成进行时|进行时|被动|否定|现在时|过去时/.test(b.innerText)
            };
        }""")
        print("BUBBLE:", json.dumps(bubble, ensure_ascii=False))

        # 8. 遍历多段落，用页面内 analyzeSentences+buildSegmentBar 收集句子类型→分段类别映射
        try:
            seg_stats = await page.evaluate("""() => {
                const blocks = Array.from(document.querySelectorAll('[data-en-annotatable]'));
                const out = {};
                let checked = 0;
                for (const b of blocks) {
                    if (checked > 40) break;
                    const raw = b.dataset.rawText || b.textContent;
                    const sents = analyzeSentences(raw);
                    for (const s of sents) {
                        if (!s.sentType) continue;
                        const key = s.sentType.label + (s.sentType.sub && s.sentType.sub.length ? '['+s.sentType.sub.join(',')+']' : '');
                        if (!out[key]) out[key] = {count:0, segs:{}};
                        out[key].count++;
                        const segs = buildSegmentBar(s);
                        // 统计分段类别
                        const clsMatch = segs.match(/class="s-seg ([^"]+)"/g) || [];
                        clsMatch.forEach(c => {
                            const cls = c.replace(/class="s-seg /,'').replace(/"/,'');
                            out[key].segs[cls] = (out[key].segs[cls]||0)+1;
                        });
                        checked++;
                    }
                }
                return out;
            }""")
            print("SEG_STATS:", json.dumps(seg_stats, ensure_ascii=False))
        except Exception as e:
            print("SEG_ERR", e)

        print("JS_ERRORS:", errors[:5])
        await browser.close()

asyncio.run(main())
