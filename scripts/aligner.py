# -*- coding: utf-8 -*-
"""aligner.py —— 中英段落智能对齐器（可复用模块）
核心：锚点（对话引号）强约束 + 长度 DP 动态时间规整。
返回 list[(zi0, zi1, ej0, ej1)] 覆盖所有 zh/en 段，每段恰好覆盖一次。
"""
import re, math

def zh_len(s):
    return len(re.sub(r"[\s\u3000]", "", s or ""))

def en_words(s):
    return len(re.findall("[A-Za-z]+", s or ""))

def is_dialog(s):
    s = (s or "").strip()
    return s.startswith(("\u201c", "\"", "\u2018", "'"))

def align(zp, ep):
    nz, ne = len(zp), len(ep)
    if nz == 0 or ne == 0:
        return []
    zl = [max(zh_len(x), 1) for x in zp]
    el = [max(en_words(x), 1) for x in ep]
    zc = [0.0]; ec = [0.0]
    for v in zl: zc.append(zc[-1] + v)
    for v in el: ec.append(ec[-1] + v)
    Z = zc[-1]; E = ec[-1]
    INF = float('inf')
    dp = [[INF]*(ne+1) for _ in range(nz+1)]
    dp[0][0] = 0.0
    zd = [is_dialog(x) for x in zp]
    ed = [is_dialog(x) for x in ep]
    for i in range(nz+1):
        for j in range(ne+1):
            if dp[i][j] >= INF: continue
            # 1:1
            if i+1 <= nz and j+1 <= ne:
                zr = zl[i]/Z; er = el[j]/E
                if zr > 0 and er > 0:
                    ratio = max(zr/er, er/zr)
                    cost = abs(math.log(ratio))
                    if zd[i] and ed[j] and ratio < 3.0:
                        cost *= 0.3
                    nd = dp[i][j] + cost
                    if nd < dp[i+1][j+1]: dp[i+1][j+1] = nd
            # 1:2 / 2:1（仅非锚点段）
            if i < nz and j < ne and not (zd[i] or ed[j]):
                if i+1 <= nz and j+2 <= ne:
                    zr = zl[i]/Z; er = (el[j]+el[j+1])/E
                    if zr > 0 and er > 0:
                        ratio = max(zr/er, er/zr)
                        cost = abs(math.log(ratio)) + 0.5
                        nd = dp[i][j] + cost
                        if nd < dp[i+1][j+2]: dp[i+1][j+2] = nd
                if i+2 <= nz and j+1 <= ne:
                    zr = (zl[i]+zl[i+1])/Z; er = el[j]/E
                    if zr > 0 and er > 0:
                        ratio = max(zr/er, er/zr)
                        cost = abs(math.log(ratio)) + 0.5
                        nd = dp[i][j] + cost
                        if nd < dp[i+2][j+1]: dp[i+2][j+1] = nd
    if dp[nz][ne] >= INF:
        return []
    path = []
    i, j = nz, ne
    while i > 0 or j > 0:
        found = False
        if i >= 1 and j >= 1:
            zr = zl[i-1]/Z; er = el[j-1]/E
            if zr > 0 and er > 0:
                ratio = max(zr/er, er/zr)
                cost = abs(math.log(ratio))
                if zd[i-1] and ed[j-1] and ratio < 3.0: cost *= 0.3
                if abs(dp[i][j] - (dp[i-1][j-1] + cost)) < 1e-6:
                    path.append((i-1, i, j-1, j)); i -= 1; j -= 1; found = True
        if not found and i >= 1 and j >= 2 and not (zd[i-1] or ed[j-2]):
            zr = zl[i-1]/Z; er = (el[j-2]+el[j-1])/E
            if zr > 0 and er > 0:
                ratio = max(zr/er, er/zr); cost = abs(math.log(ratio)) + 0.5
                if abs(dp[i][j] - (dp[i-1][j-2] + cost)) < 1e-6:
                    path.append((i-1, i, j-2, j)); i -= 1; j -= 2; found = True
        if not found and i >= 2 and j >= 1 and not (zd[i-2] or ed[j-1]):
            zr = (zl[i-2]+zl[i-1])/Z; er = el[j-1]/E
            if zr > 0 and er > 0:
                ratio = max(zr/er, er/zr); cost = abs(math.log(ratio)) + 0.5
                if abs(dp[i][j] - (dp[i-2][j-1] + cost)) < 1e-6:
                    path.append((i-2, i, j-1, j)); i -= 2; j -= 1; found = True
        if not found:
            if i > 0 and j > 0:
                path.append((i-1, i, j-1, j)); i -= 1; j -= 1
            elif i > 0:
                path.append((i-1, i, j, j)); i -= 1
            elif j > 0:
                path.append((i, i, j-1, j)); j -= 1
            else:
                break
    path.reverse()
    return path

def build_pairs(zp, ep):
    """用 align 结果重建 pairs，返回 list[{'zh','en'}]。"""
    path = align(zp, ep)
    pairs = []
    for (zi0, zi1, ej0, ej1) in path:
        z = "".join(zp[zi0:zi1])
        e = "".join(ep[ej0:ej1])
        pairs.append({"zh": z, "en": e})
    return pairs

def audit(zp, ep):
    """检查覆盖完整性。返回 (覆盖通过, z_miss, e_miss)。"""
    path = align(zp, ep)
    nz = len(zp); ne = len(ep)
    zc = [0]*nz; ec = [0]*ne
    for a, b, c, d in path:
        for k in range(a, b): zc[k] += 1
        for k in range(c, d): ec[k] += 1
    zm = sum(1 for v in zc if v != 1)
    em = sum(1 for v in ec if v != 1)
    return (zm == 0 and em == 0), zm, em
