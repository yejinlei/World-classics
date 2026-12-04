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
    return s.startswith(("\u201c", "\"", "\u2018", "'", "「", "『"))

def extract_nums(s):
    """提取 >=2 位的阿拉伯数字（年份/日期/金额等），作为强语义锚点。"""
    if not s:
        return frozenset()
    return frozenset(re.findall(r"\d{2,}", s))

def _pair_cost(zr, er, zd_i, ed_j, zn_i, en_j):
    ratio = max(zr/er, er/zr)
    cost = abs(math.log(ratio))
    if zd_i and ed_j and ratio < 3.0:
        cost *= 0.3
    if zn_i and en_j and (zn_i & en_j) and ratio < 3.5:
        cost *= 0.25
    return cost

def _align_k(zp, ep, K, zl, el, zc, ec, Z, E, zd, ed, znums, enums, INF, band=None):
    """给定 K 的 DP 对齐（支持 Sakoe-Chiba 窄带加速大章）。返回 (dp, 可达)。"""
    nz, ne = len(zp), len(ep)
    dp = [[INF]*(ne+1) for _ in range(nz+1)]
    dp[0][0] = 0.0
    invZ = 1.0 / Z
    invE = 1.0 / E
    zr_arr = [v * invZ for v in zl]
    er_arr = [v * invE for v in el]
    zc_arr = [v * invZ for v in zc]
    ec_arr = [v * invE for v in ec]
    mlog = math.log
    slope = (ne / nz) if nz else 1.0

    for i in range(nz+1):
        row = dp[i]
        if band is not None:
            center = int(i * slope)
            j_lo = max(0, center - band)
            j_hi = min(ne, center + band)
        else:
            j_lo = 0
            j_hi = ne
        has_i1 = (i + 1 <= nz)
        if has_i1:
            row1 = dp[i+1]
            zri = zr_arr[i]
            zdi = zd[i]
            zni = znums[i]
        for j in range(j_lo, j_hi + 1):
            cur = row[j]
            if cur >= INF:
                continue
            if has_i1 and j + 1 <= ne:
                erj = er_arr[j]
                if zri > 0.0 and erj > 0.0:
                    ratio = zri / erj if zri >= erj else erj / zri
                    cost = mlog(ratio)
                    if zdi and ed[j] and ratio < 3.0:
                        cost *= 0.3
                    if zni and enums[j] and (zni & enums[j]) and ratio < 3.5:
                        cost *= 0.25
                    nd = cur + cost
                    if nd < row1[j+1]:
                        row1[j+1] = nd
            for k in range(2, K+1):
                pen = 0.35 + 0.15*(k-2)
                if has_i1 and j + k <= ne:
                    er = ec_arr[j+k] - ec_arr[j]
                    if zri > 0.0 and er > 0.0:
                        ratio = zri / er if zri >= er else er / zri
                        base = mlog(ratio)
                        if zni and ratio < 3.5:
                            for m in range(j, j+k):
                                if enums[m] and (zni & enums[m]):
                                    base *= 0.5
                                    break
                        nd = cur + base + pen
                        if nd < row1[j+k]:
                            row1[j+k] = nd
                if i + k <= nz and j + 1 <= ne:
                    zr = zc_arr[i+k] - zc_arr[i]
                    erj = er_arr[j]
                    if zr > 0.0 and erj > 0.0:
                        ratio = zr / erj if zr >= erj else erj / zr
                        base = mlog(ratio)
                        enj = enums[j]
                        if enj and ratio < 3.5:
                            for m in range(i, i+k):
                                if znums[m] and (znums[m] & enj):
                                    base *= 0.5
                                    break
                        nd = cur + base + pen
                        if nd < dp[i+k][j+1]:
                            dp[i+k][j+1] = nd
    return dp, dp[nz][ne] < INF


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
    zd = [is_dialog(x) for x in zp]
    ed = [is_dialog(x) for x in ep]
    znums = [extract_nums(x) for x in zp]
    enums = [extract_nums(x) for x in ep]
    # K 自适应：普通书 1:1/1:2/2:1 够用；戏剧/诗行式（zh/en 段落数悬殊）才需大 K。
    ratio_n = max(nz, ne) / min(nz, ne) if min(nz, ne) > 0 else 1.0
    K = 6 if ratio_n > 1.9 else 2
    # 大章（nz*ne > 200k）启用 Sakoe-Chiba 窄带，不可达时自动放宽至全矩阵
    band = max(120, int(0.12 * max(nz, ne))) if (nz * ne > 200000) else None
    dp, reach = _align_k(zp, ep, K, zl, el, zc, ec, Z, E, zd, ed, znums, enums, INF, band=band)
    if not reach and band is not None:
        dp, reach = _align_k(zp, ep, K, zl, el, zc, ec, Z, E, zd, ed, znums, enums, INF, band=None)
    if not reach and K != 6:
        dp, reach = _align_k(zp, ep, 6, zl, el, zc, ec, Z, E, zd, ed, znums, enums, INF, band=band)
        if not reach and band is not None:
            dp, reach = _align_k(zp, ep, 6, zl, el, zc, ec, Z, E, zd, ed, znums, enums, INF, band=None)
        K = 6
    if not reach:
        return []
    path = []
    i, j = nz, ne
    while i > 0 or j > 0:
        found = False
        if i >= 1 and j >= 1:
            zr = zl[i-1]/Z; er = el[j-1]/E
            if zr > 0 and er > 0:
                cost = _pair_cost(zr, er, zd[i-1], ed[j-1], znums[i-1], enums[j-1])
                if abs(dp[i][j] - (dp[i-1][j-1] + cost)) < 1e-6:
                    path.append((i-1, i, j-1, j)); i -= 1; j -= 1; found = True
        for k in range(2, K+1):
            if found: break
            if i >= 1 and j >= k:
                zr = zl[i-1]/Z; er = (ec[j]-ec[j-k])/E
                if zr > 0 and er > 0:
                    ratio = max(zr/er, er/zr)
                    base = abs(math.log(ratio))
                    if znums[i-1] and ratio < 3.5 and any(znums[i-1] & enums[m] for m in range(j-k, j)):
                        base *= 0.5
                    cost = base + 0.35 + 0.15*(k-2)
                    if abs(dp[i][j] - (dp[i-1][j-k] + cost)) < 1e-6:
                        path.append((i-1, i, j-k, j)); i -= 1; j -= k; found = True
            if i >= k and j >= 1:
                zr = (zc[i]-zc[i-k])/Z; er = el[j-1]/E
                if zr > 0 and er > 0:
                    ratio = max(zr/er, er/zr)
                    base = abs(math.log(ratio))
                    if enums[j-1] and ratio < 3.5 and any(znums[m] & enums[j-1] for m in range(i-k, i)):
                        base *= 0.5
                    cost = base + 0.35 + 0.15*(k-2)
                    if abs(dp[i][j] - (dp[i-k][j-1] + cost)) < 1e-6:
                        path.append((i-k, i, j-1, j)); i -= k; j -= 1; found = True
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
        e = " ".join(ep[ej0:ej1])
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
