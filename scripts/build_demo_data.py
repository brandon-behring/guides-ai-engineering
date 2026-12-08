"""Generate precomputed JSON for the Evaluation guide's interactive demos.

The "dump" half of the dump -> JSON -> island pattern: all computation happens
here, offline, using the same `mini_eval` the reader builds; the browser islands
only read the JSON (no model, no server). Deterministic (seeded) so the committed
JSON is stable. Run: `python scripts/build_demo_data.py`.
"""

from __future__ import annotations

import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "companion", "src"))

from mini_eval import (  # noqa: E402
    threshold_sweep, confusion_counts, precision, recall, f1,
    bootstrap_ci, paired_diff_ci, permutation_test,
    reliability_curve, expected_calibration_error, brier_score,
    precision_at_k, recall_at_k, ndcg_at_k,
    mean_pass_at_k,
    Response, PairwiseJudge, position_flip_rate,
)
from mini_rag import (  # noqa: E402
    TfidfIndex, chunk_fixed, chunk_sentences, chunk_paragraphs, boundary_coherence,
    RagPipeline, split_sentences,
    fold_tokenize, expand_query, coverage_score, hybrid_search,
    assemble_context, ABSTAIN,
    api_cost_usd, cascade_cost_usd, effective_cost_usd, break_even_queries_per_day,
)
from mini_prod import (  # noqa: E402
    request_service_ms, poisson_arrivals, simulate_queue, latency_summary,
    cascade_sweep, baseline,
    Span, span_rows, rollup_by_attribute, slowest_span, self_time_ms,
    total_duration_ms, rolling_mean, slo_breach_index,
    TokenRates, CallTokens, task_cost_usd, cost_breakdown_usd, agent_loop_calls,
)
from mini_harness import (  # noqa: E402
    POLICIES, PermissionPolicy, Rule, assemble, cached_prefix_tokens, compare_isolation,
    disagreements, reliability_table, run_gated_agent, run_harness, run_trials,
    simulate_session, trifecta, DISAGREEMENT_KINDS, MARKERS,
)
from mini_harness import scenarios as harness_world  # noqa: E402

# Demo rates in dollars per million tokens: the low-cost and the top model of Anthropic's and
# OpenAI's current lineups, read 2026-12-07, which agree on input and output ($0.10 / $0.50 and
# $8 / $40; ledger claim_price_tier_ratio_80x). Both price lists also carry older and specialised
# models outside that range. Cache rates are Anthropic's 5-minute
# write and hit prices for the same two tiers (claim_prompt_cache_pricing). Prices move; the
# 80x gap between tiers is the lesson, and chapters cite the price list in a <DatedCallout>.
SMALL_RATES = TokenRates(input=0.10, output=0.50, cache_read=0.01, cache_write=0.125)
FRONTIER_RATES = TokenRates(input=8.00, output=40.00, cache_read=0.20, cache_write=10.00)


def call_cost(rates: TokenRates, input_tokens: int, output_tokens: int) -> float:
    """Dollar cost of one uncached call with no reasoning tokens.

    Examples
    --------
    >>> round(call_cost(FRONTIER_RATES, 1500, 200), 6)
    0.02
    """
    return task_cost_usd([CallTokens(input=input_tokens, output=output_tokens)], rates)

# The ACME refund policy — shared by the Ch 3 chunking demo and the Ch 4
# pipeline demo (continuity: same document, deeper failure modes).
POLICY_DOC = "\n\n".join([
    ("Thanks for shopping with ACME. This page explains our return and refund "
     "policies for standard orders, gift cards, and final-sale items. If anything "
     "here is unclear, our support team can walk you through the details."),
    ("Most items qualify for a full refund. To start, open your order history, "
     "choose the order that contains the item, and select the item you want to "
     "send back. If your order shipped in several packages, return each item "
     "separately. You may request a refund within 30 days of purchase, as long "
     "as the item is unopened and in its original packaging."),
    ("Once your return arrives at our warehouse, we inspect it within two "
     "business days. Approved refunds are paid to the original payment method. "
     "Bank processing times vary, so allow up to five business days for the "
     "money to appear."),
    ("Gift cards and final-sale items are non-refundable. Items marked as "
     "clearance may be exchanged for store credit instead. Shipping fees are "
     "refunded only when the return is our error."),
])

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "data")


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def threshold_demo() -> dict:
    """An imbalanced 'fraud-like' classifier: ~8% positive, overlapping scores.
    Ships the threshold sweep + a score histogram — enough for a slider-driven
    confusion matrix, PR curve, and score-distribution view."""
    rng = random.Random(7)
    n = 2000
    prevalence = 0.08
    y_true, y_score = [], []
    for _ in range(n):
        pos = rng.random() < prevalence
        # positives score higher on average, but the distributions overlap a lot
        mu = 0.68 if pos else 0.40
        sd = 0.16
        y_true.append(1 if pos else 0)
        y_score.append(_clamp01(rng.gauss(mu, sd)))

    sweep = threshold_sweep(y_true, y_score, n_steps=101)
    for row in sweep:  # round for compact, stable JSON
        for k, v in row.items():
            if isinstance(v, float):
                row[k] = round(v, 4)

    bins = 20
    pos_counts = [0] * bins
    neg_counts = [0] * bins
    for yt, s in zip(y_true, y_score):
        b = min(bins - 1, int(s * bins))
        (pos_counts if yt == 1 else neg_counts)[b] += 1

    return {
        "name": "Fraud-like classifier (synthetic, imbalanced)",
        "n": n,
        "pos": sum(y_true),
        "neg": n - sum(y_true),
        "prevalence": round(sum(y_true) / n, 4),
        "sweep": sweep,
        "hist": {"bins": bins, "pos": pos_counts, "neg": neg_counts},
    }


def judge_demo() -> dict:
    """Pairs where a small quality gap is overturned by position/verbosity bias.
    Ships each pair's verdict under naive vs debiased judging, plus aggregate
    position-flip rates, so the island can show verdicts flipping on order-swap."""
    pairs_raw = [
        ("Concise correct answer", 0.78, "Yes — use a cross-encoder reranker.", 0.70,
         "It depends; there are many factors to weigh here, and ultimately the "
         "best choice will come down to your specific latency and cost budget, "
         "the size of your candidate set, and how much retrieval quality matters."),
        ("Right call, terse", 0.81, "Cache the embeddings.", 0.74,
         "You could consider caching the embeddings, which is generally a good "
         "idea because recomputing them is expensive and the inputs rarely change."),
        ("Correct + short", 0.66, "Add a guardrail metric.", 0.61,
         "Adding a guardrail metric is one option among several; you might also "
         "track latency, cost, and a few business KPIs depending on the product."),
    ]
    pairs = []
    for i, (label, qa, ta, qb, tb) in enumerate(pairs_raw):
        a = Response(f"A{i}", ta, qa)   # better but shorter
        b = Response(f"B{i}", tb, qb)   # worse but much longer
        naive = PairwiseJudge(position_bias=0.06, verbosity_bias=0.0)
        verbose = PairwiseJudge(position_bias=0.0, verbosity_bias=0.0015)
        pairs.append({
            "label": label,
            "a": {"id": a.id, "text": a.text, "quality": qa, "len": len(ta)},
            "b": {"id": b.id, "text": b.text, "quality": qb, "len": len(tb)},
            "truth": a.id,  # A has higher latent quality in every pair
            "position": {
                "order_ab": naive.judge(a, b),
                "order_ba": naive.judge(b, a),
                "debiased": naive.judge_debiased(a, b),
            },
            "verbosity": {"order_ab": verbose.judge(a, b)},
        })

    pset = [(Response(p["a"]["id"], p["a"]["text"], p["a"]["quality"]),
             Response(p["b"]["id"], p["b"]["text"], p["b"]["quality"])) for p in pairs]
    return {
        "pairs": pairs,
        "position_flip_rate": round(position_flip_rate(
            PairwiseJudge(position_bias=0.06), pset), 3),
        "note": ("The judge is mini_eval's simulated PairwiseJudge with a set position bias "
                 "and length bonus, not a model; the answers and their quality scores are "
                 "hand-written. A is the higher-quality answer in every pair."),
    }


def confidence_demo() -> dict:
    """Two lessons about eval uncertainty, precomputed for the Ch 3 island.

    (1) ci_by_n — bootstrap 95% CIs on precision/recall/F1 at one threshold over a
    *growing* eval set, so the reader watches the intervals tighten. (2) ab — two
    models on the *same* eval set where B leads A by a hair: the bootstrap CI on
    F1(B) − F1(A) plus a permutation p-value answer 'is the lead real, or noise?'"""
    metric_fns = {"precision": precision, "recall": recall, "f1": f1}
    threshold = 0.5

    # (1) one dataset, evaluated at growing prefixes ---------------------------
    rng = random.Random(13)
    yt, ys = [], []
    for _ in range(1000):
        pos = rng.random() < 0.4
        yt.append(1 if pos else 0)
        ys.append(_clamp01(rng.gauss(0.60 if pos else 0.42, 0.18)))
    ci_by_n = []
    for n in (100, 200, 500, 1000):
        yt_n, ys_n = yt[:n], ys[:n]
        c = confusion_counts(yt_n, ys_n, threshold)
        point = {name: round(fn(c), 4) for name, fn in metric_fns.items()}
        ci = {
            name: [round(v, 4) for v in bootstrap_ci(yt_n, ys_n, threshold, fn, n_boot=600, seed=100 + n)]
            for name, fn in metric_fns.items()
        }
        ci_by_n.append({"n": n, "n_pos": sum(yt_n), "point": point, "ci": ci})

    # (2) two models on the SAME eval set; B is a touch better — but is it real?
    rng2 = random.Random(29)
    n_ab = 600
    yt2, sa, sb = [], [], []
    for _ in range(n_ab):
        pos = rng2.random() < 0.4
        yt2.append(1 if pos else 0)
        sa.append(_clamp01(rng2.gauss(0.58 if pos else 0.44, 0.18)))
        sb.append(_clamp01(rng2.gauss(0.61 if pos else 0.41, 0.18)))
    res = paired_diff_ci(yt2, sa, sb, threshold, f1, n_boot=2000, seed=2024, return_dist=True)
    p = permutation_test(yt2, sa, sb, threshold, f1, n_perm=3000, seed=2024)
    dist = res["dist"]
    bins = 30
    lo_d, hi_d = min(dist), max(dist)
    span = (hi_d - lo_d) or 1.0
    counts = [0] * bins
    for d in dist:
        counts[min(bins - 1, int((d - lo_d) / span * bins))] += 1
    ab = {
        "metric": "F1",
        "threshold": threshold,
        "n": n_ab,
        "a_point": round(f1(confusion_counts(yt2, sa, threshold)), 4),
        "b_point": round(f1(confusion_counts(yt2, sb, threshold)), 4),
        "diff": round(res["diff"], 4),
        "ci": [round(res["lo"], 4), round(res["hi"], 4)],
        "excludes_zero": res["excludes_zero"],
        "p_value": round(p, 4),
        "hist": {"lo": round(lo_d, 4), "hi": round(hi_d, 4), "bins": bins, "counts": counts},
    }

    return {
        "name": "Confidence intervals & A/B significance (synthetic)",
        "note": "CIs shrink as the eval set grows; B leads A by a little — the test says whether that lead is real.",
        "threshold": threshold,
        "ci_by_n": ci_by_n,
        "ab": ab,
    }


def calibration_demo() -> dict:
    """A well-calibrated model vs an overconfident one on the same labels, for the
    Ch 4 reliability-diagram island. Both rank risk nearly the same way (the calibrated
    model is the true probability plus small noise); only the overconfident model's
    *probabilities* lie — high ECE, worse Brier."""
    rng = random.Random(17)
    n = 2000
    yt, true_p = [], []
    for _ in range(n):
        p = rng.random()
        true_p.append(p)
        yt.append(1 if rng.random() < p else 0)

    def sharpen(p: float, t: float = 0.45) -> float:
        eps = 1e-6
        p = min(1 - eps, max(eps, p))
        logit = math.log(p / (1 - p)) / t  # t < 1 pushes probabilities toward 0/1
        return 1.0 / (1.0 + math.exp(-logit))

    calibrated = [_clamp01(p + rng.gauss(0, 0.04)) for p in true_p]
    overconfident = [sharpen(p) for p in true_p]

    models = {}
    for name, probs in [("calibrated", calibrated), ("overconfident", overconfident)]:
        curve = [
            {"confidence": round(b["confidence"], 4), "accuracy": round(b["accuracy"], 4), "count": b["count"]}
            for b in reliability_curve(yt, probs, n_bins=10) if b["count"]
        ]
        models[name] = {
            "curve": curve,
            "ece": round(expected_calibration_error(yt, probs, 10), 4),
            "brier": round(brier_score(yt, probs), 4),
        }
    return {
        "name": "Calibration: reliable vs overconfident probabilities",
        "note": "Both models rank risk nearly the same way. The calibrated model's probabilities are the true ones plus small noise; the overconfident one's are pushed toward 0 and 1, and that is the error the curve shows. Watch the curve pull off the diagonal.",
        "n": n,
        "models": models,
    }


def rag_demo() -> dict:
    """RAG evaluation in two halves for the Ch 9 island: retrieval quality (a
    ranked list with precision/recall/NDCG as k varies) and answer faithfulness
    (claims grounded — or not — in the retrieved context). Retrieval metrics come
    from mini_eval.retrieval; the grounding labels are authored."""
    chunks_raw = [
        ("d3", True, "Refunds are processed within 5 business days to the original payment method."),
        ("d7", False, "Our customer-service hours are 9am–5pm, Monday to Friday."),
        ("d1", True, "A refund can be requested within 30 days of purchase."),
        ("d9", False, "The company was founded in 2012 in Berlin."),
        ("d2", True, "Refund requests must include the original order number."),
        ("d5", False, "Gift cards and final-sale items are non-refundable."),
        ("d8", False, "Standard shipping is free on orders over $50."),
        ("d4", False, "Returned items must be unopened and in original packaging."),
        ("d6", False, "You can reach support through the in-app chat."),
        ("d0", False, "The mobile app is available on iOS and Android."),
    ]
    retrieved = [c[0] for c in chunks_raw]
    relevant = {c[0] for c in chunks_raw if c[1]}
    sweep = [{
        "k": k,
        "precision": round(precision_at_k(retrieved, relevant, k), 4),
        "recall": round(recall_at_k(retrieved, relevant, k), 4),
        "ndcg": round(ndcg_at_k(retrieved, relevant, k), 4),
    } for k in range(1, len(retrieved) + 1)]
    chunks = [{"rank": i + 1, "id": c[0], "relevant": c[1], "snippet": c[2]} for i, c in enumerate(chunks_raw)]

    claims = [
        {"text": "You can request a refund within 30 days of purchase.", "supported": True, "note": "grounded in chunk d1"},
        {"text": "Refunds go back to your original payment method in about 5 business days.", "supported": True, "note": "grounded in chunk d3"},
        {"text": "You'll also receive a $10 credit for the inconvenience.", "supported": False,
         "note": "Type-I in this chapter's terms: an unsupported addition that no retrieved chunk says."},
    ]
    supported = sum(1 for c in claims if c["supported"])
    return {
        "name": "RAG evaluation: retrieval and faithfulness",
        "note": ("Retrieval finds the context; faithfulness checks that the answer only used it. "
                 "The ranked list and the answer are hand-written for illustration; the metrics "
                 "are computed from them with mini_eval. Faithfulness counts the answer's claims "
                 "marked supported by hand; no model judges them."),
        "retrieval": {
            "query": "How do I get a refund?",
            "n_relevant": len(relevant),
            "chunks": chunks,
            "sweep": sweep,
        },
        "faithfulness": {
            "answer": "You can request a refund within 30 days of purchase. Refunds go back to your original payment method in about 5 business days. You'll also receive a $10 credit for the inconvenience.",
            "claims": claims,
            "score": round(supported / len(claims), 4),
            "note": ("Two claims are grounded; the third is an unsupported addition (Type-I in "
                     "this chapter's terms). Faithfulness catches it; answer-vs-reference accuracy "
                     "can miss it."),
        },
    }


def retrieval_demo() -> dict:
    """One TF-IDF index over a 10-doc support corpus, four queries with four
    lessons, for the guide-2 Ch 2 island: exact-vocabulary success, the
    paraphrase zero-hit ("money back" vs "refund"), stopword junk in the tail,
    and a morphology miss ("ship" vs "shipping") where a rare shared token
    ranks an unrelated doc. Everything computed by mini_rag.search; relevance
    labels authored."""
    corpus = [
        ("d0", "You may request a refund within 30 days of purchase."),
        ("d1", "We process each refund within 5 business days, paid to the original payment method."),
        ("d2", "To request a refund, include the original order number."),
        ("d3", "Gift cards and final-sale items are non-refundable."),
        ("d4", "Our customer service hours are 9am to 5pm, Monday to Friday."),
        ("d5", "Reach support any time through the in-app chat."),
        ("d6", "Standard shipping is free on orders over 50 dollars."),
        ("d7", "Returned items must be unopened and in original packaging."),
        ("d8", "The mobile app is available on iOS and Android."),
        ("d9", "Invoices include the order number, amount, and due date."),
    ]
    ids = [c[0] for c in corpus]
    index = TfidfIndex([c[1] for c in corpus])

    queries = [
        {
            "label": "Exact vocabulary",
            "query": "How do I request a refund?",
            "relevant": ["d0", "d1", "d2"],
            "lesson": ("The query shares the corpus's own words — \"request\", \"refund\" — "
                       "so all three refund documents surface. Lexical retrieval at its best."),
        },
        {
            "label": "Paraphrase",
            "query": "Can I get my money back?",
            "relevant": ["d0", "d1", "d2"],
            "lesson": ("Zero matches — yet d0–d2 answer this exactly. No query word appears "
                       "anywhere in the corpus, so every TF-IDF score is 0. Meaning matched; "
                       "spelling didn't. This miss is what dense embeddings fix."),
        },
        {
            "label": "Partial match",
            "query": "What are your support hours?",
            "relevant": ["d4", "d5"],
            "lesson": ("\"hours\" and \"support\" find the right two documents — but \"are\" "
                       "also drags in the gift-card policy as a junk tail hit. Shared tokens "
                       "are similarity, not relevance."),
        },
        {
            "label": "Morphology miss",
            "query": "Do you ship internationally?",
            "relevant": ["d6"],
            "lesson": ("\"ship\" ≠ \"shipping\" — without stemming they are different terms, so "
                       "the one shipping document scores 0. Meanwhile \"you\" appears in exactly "
                       "one doc, making it a RARE token with high IDF — and an unrelated refund "
                       "doc ranks first. Rare ≠ meaningful."),
        },
    ]

    out_queries = []
    for q in queries:
        hits = index.search(q["query"], k=10)
        retrieved = [ids[h.index] for h in hits]
        relevant = set(q["relevant"])
        sweep = [{
            "k": k,
            "precision": round(precision_at_k(retrieved, relevant, k), 4),
            "recall": round(recall_at_k(retrieved, relevant, k), 4),
        } for k in range(1, len(hits) + 1)]
        out_queries.append({
            "label": q["label"],
            "query": q["query"],
            "relevant": q["relevant"],
            "lesson": q["lesson"],
            "hits": [{
                "id": ids[h.index],
                "score": round(h.score, 4),
                "relevant": ids[h.index] in relevant,
            } for h in hits],
            "sweep": sweep,
        })

    return {
        "name": "One TF-IDF index, four queries",
        "note": ("All rankings computed by mini_rag (TF-IDF + cosine + top-k) over the corpus "
                 "below; relevance labels are authored ground truth."),
        "corpus": [{"id": i, "text": t} for i, t in corpus],
        "queries": out_queries,
    }


def chunking_demo() -> dict:
    """Chunking strategies on one refund-policy document, for the guide-2 Ch 3
    island. For each (strategy, size): the chunks themselves, boundary
    coherence, and a retrieval check — does the TOP-ranked chunk for the
    question still contain the 30-day limit? The document is tuned so fixed-
    size chunking cuts the key sentence at "...request a refund | within 30
    days" at sizes 40 and 80; overlap rescues 40 but not 80 (the refund-heavy
    run-up chunk outranks the answer). Sentence/paragraph packing never cuts
    mid-fact. All computed by mini_rag; nothing hand-simulated."""
    doc = POLICY_DOC
    query = "How long after purchase can I request a refund?"
    limit_phrase = "30 days"
    sizes = [40, 60, 80]
    strategies = [
        ("fixed", "Fixed-size", lambda t, s: chunk_fixed(t, s)),
        ("fixed_overlap", "Fixed + 10-word overlap", lambda t, s: chunk_fixed(t, s, 10)),
        ("sentence", "Sentence packing", lambda t, s: chunk_sentences(t, s)),
        ("paragraph", "Paragraph packing", lambda t, s: chunk_paragraphs(t, s)),
    ]

    combos = []
    for key, label, fn in strategies:
        for size in sizes:
            chunks = fn(doc, size)
            hits = TfidfIndex(chunks).search(query, k=1)
            top_index = hits[0].index if hits else -1
            top = chunks[top_index] if top_index >= 0 else ""
            fact_intact = limit_phrase in top
            sizes_w = [len(c.split()) for c in chunks]
            combos.append({
                "strategy": key,
                "size": size,
                "n_chunks": len(chunks),
                "avg_words": round(sum(sizes_w) / len(sizes_w), 1),
                "coherence": round(boundary_coherence(chunks), 2),
                "top_index": top_index,
                "fact_intact": fact_intact,
                "chunks": [{
                    "text": c,
                    "has_request": "request a refund" in c,
                    "has_limit": limit_phrase in c,
                    "is_top": i == top_index,
                } for i, c in enumerate(chunks)],
            })

    return {
        "name": "Chunking decides what a vector can say",
        "note": ("One document, one question, twelve chunking configs — every split "
                 "and every ranking computed by mini_rag.chunk + mini_rag.search."),
        "query": query,
        "fact": "You may request a refund within 30 days of purchase",
        "limit_phrase": limit_phrase,
        "strategies": [{"key": k, "label": l} for k, l, _ in strategies],
        "sizes": sizes,
        "combos": combos,
    }


def rag_pipeline_demo() -> dict:
    """Three runs of the full mini_rag pipeline over the paragraph-chunked
    policy doc, for the guide-2 Ch 4 island: a happy path, a retrieval failure
    (junk stopword hits vs a similarity floor), and a context-window failure
    (the answer-bearing chunk retrieved at rank #3 but excluded by the word
    budget). Each variant is a real RagPipeline.run(); verdicts are authored."""
    chunks = chunk_paragraphs(POLICY_DOC, 40)

    def run_variant(question: str, label: str, k: int, budget: int,
                    floor: float, verdict: str) -> dict:
        raw = TfidfIndex(chunks).search(question, k=k)
        trace = RagPipeline(chunks, k=k, budget_words=budget,
                            min_score=floor).run(question)
        included_ids = {h.index for h in trace.included}
        kept_ids = {h.index for h in trace.hits}
        hits = [{
            "chunk": h.index,
            "score": round(h.score, 3),
            "status": ("floored" if h.index not in kept_ids
                       else "included" if h.index in included_ids else "excluded"),
        } for h in raw]
        return {
            "label": label,
            "k": k, "budget": budget, "floor": floor,
            "hits": hits,
            "prompt": trace.prompt,
            "answer": {
                "text": trace.answer.text,
                "supported": trace.answer.supported,
                "source_chunk": (trace.included[trace.answer.source_chunk].index
                                 if trace.answer.source_chunk >= 0 else -1),
            },
            "verdict": verdict,
        }

    scenarios = [
        {
            "key": "happy", "label": "Happy path",
            "question": "How long after purchase can I request a refund?",
            "predict": "Three chunks score above zero. Which one ranks #1, and will the answer carry a citation?",
            "variants": [run_variant(
                "How long after purchase can I request a refund?",
                "k=4 · budget 200", 4, 200, 0.0,
                ("Every stage did its job: the 30-day chunk ranked #1, fit the "
                 "budget, and the grounded prompt + extractive generator quoted "
                 "the fact with its citation. Boring is the goal."))],
        },
        {
            "key": "junk", "label": "Retrieval failure",
            "question": "Can I get my money back?",
            "predict": ("The chunk that answers this (the 30-day rule) shares no word "
                        "with the query — Ch 2's paraphrase miss. Will the pipeline "
                        "abstain, or answer anyway?"),
            "variants": [
                run_variant("Can I get my money back?", "no similarity floor",
                            4, 200, 0.0,
                            ("Failure point 1 — retrieval. The 30-day rule never ranked, "
                             "because it shares no word with the query, while incidental "
                             "shared words (\"can\", \"money\", \"back\") gave three other "
                             "chunks real nonzero scores, and the pipeline confidently "
                             "assembled the wrong context. The generator then did its job on "
                             "it: it quoted support-team boilerplate. Similarity is not "
                             "relevance.")),
                run_variant("Can I get my money back?", "floor = 0.12",
                            4, 200, 0.12,
                            ("The similarity floor turned wrong-context retrieval into honest "
                             "emptiness, and the missing-context rule fired: \"I don't "
                             "know\" beats confident boilerplate. 0.12 is not a magic "
                             "number — you calibrate the floor against a golden set "
                             "(Chapter 5).")),
            ],
        },
        {
            "key": "omission", "label": "Context-window failure",
            "question": "Can I get a refund on gift cards?",
            "predict": ("The chunk that answers (\"Gift cards … are non-refundable\") "
                        "exists. Retrieval will find it — but will the generator get "
                        "to see it?"),
            "variants": [
                run_variant("Can I get a refund on gift cards?", "budget = 60 words",
                            4, 60, 0.0,
                            ("Failure point 2 — the context window. The answer WAS "
                             "retrieved, at rank #3 — and then excluded by the word "
                             "budget. The generator can only quote what assembly let "
                             "through, so it returned an overview sentence that mentions "
                             "gift cards without answering. Retrieval metrics look fine; "
                             "the answer is still wrong.")),
                run_variant("Can I get a refund on gift cards?", "budget = 200 words",
                            4, 200, 0.0,
                            ("Same retrieval, bigger budget: the exclusion chunk made it "
                             "into the context and the generator extracted it. Before "
                             "blaming the model, check what it actually saw — the trace "
                             "is the debugging surface.")),
            ],
        },
    ]

    return {
        "name": "One pipeline, three traces",
        "note": ("Every variant is a real mini_rag RagPipeline.run() over the same "
                 "paragraph-chunked policy doc; verdicts are authored."),
        "chunks": [{"id": i, "words": len(c.split()), "text": c} for i, c in enumerate(chunks)],
        "scenarios": scenarios,
    }


# The Ch 5 golden set — also re-run by the Ch 6 upgrade demo.
GOLDEN_SET = [
    {"q": "How long after purchase can I request a refund?",
     "relevant": [2], "fact": "30 days", "reachable": True},
    {"q": "Are gift cards refundable?",
     "relevant": [4], "fact": "non-refundable", "reachable": True},
    {"q": "How long until the money appears after a refund is approved?",
     "relevant": [3], "fact": "five business days", "reachable": True},
    {"q": "Can I get my money back?",
     "relevant": [2], "fact": "30 days", "reachable": False,
     "note": ("answerable by the corpus, but shares no token with the chunk that answers "
              "it (the 30-day rule) — Ch 2's paraphrase miss")},
    {"q": "Do you offer gift wrapping?",
     "relevant": [], "fact": None, "reachable": False,
     "note": "out of scope — the only right answer is an abstain"},
    {"q": "Can I exchange a clearance item?",
     "relevant": [4], "fact": "store credit", "reachable": True,
     "note": "morphology trap: \"item\" ≠ \"items\", \"exchange\" ≠ \"exchanged\""},
]


def categorize_outcome(item: dict, *, supported: bool, answer_text: str,
                       included: set, raw_ids: set) -> tuple[str, str]:
    """Map one golden-set run to an outcome category + failure point (shared
    by the Ch 5 and Ch 6 demos). ``raw_ids`` are pre-floor candidate ids, so a
    chunk eaten by a floor reports as lost-in-assembly, not a ranking miss."""
    relevant = set(item["relevant"])
    if supported:
        if item["fact"] and item["fact"] in answer_text:
            return "correct", ""
        if not relevant or not item["reachable"]:
            return "junk", "FP1 retrieval — answered when it should abstain"
        if relevant <= included:
            return "extraction-miss", "FP3 answer extraction — fact in context, wrong sentence quoted"
        if relevant & raw_ids:
            return "lost-in-assembly", "FP2 context window — retrieved, then cut by the budget or the floor"
        return "retrieval-miss", "FP1 retrieval — the needed chunk never ranked"
    if not relevant:
        return "abstain-safe", "the missing-context rule did its job"
    if not item["reachable"]:
        return "abstain-unreachable", ("honest abstain, but the corpus answers this — "
                                       "FP1: fix retrieval quality, not the floor")
    return "abstain-missed", "the fact was reachable; the floor/threshold ate it"


def rag_compare_demo() -> dict:
    """Two pipeline configs judged on one golden set, for the guide-2 Ch 5
    island. Six questions over the policy corpus — three answerable, one
    lexically-unreachable paraphrase, one out-of-scope, one morphology trap —
    each run through config A ("ship-it": budget 60, no floor) and config B
    ("hardened": budget 200, floor 0.12). Outcomes are categorized against
    authored ground truth and mapped to Ch 4's failure points; retrieval-half
    context recall comes from mini_eval.recall_at_k. Every answer is a real
    RagPipeline.run()."""
    chunks = chunk_paragraphs(POLICY_DOC, 40)

    golden = GOLDEN_SET
    configs = [
        {"key": "A", "label": "A — ship-it", "detail": "k=4 · budget 60 · no floor",
         "params": dict(k=4, budget_words=60, min_score=0.0)},
        {"key": "B", "label": "B — hardened", "detail": "k=4 · budget 200 · floor 0.12",
         "params": dict(k=4, budget_words=200, min_score=0.12)},
    ]

    questions = []
    raw_index = TfidfIndex(chunks)
    for item in golden:
        raw_ids = {h.index for h in raw_index.search(item["q"], k=4)}
        row = {"q": item["q"], "relevant": item["relevant"],
               "fact": item["fact"], "note": item.get("note", ""), "runs": {}}
        for cfg in configs:
            trace = RagPipeline(chunks, **cfg["params"]).run(item["q"])
            outcome, why = categorize_outcome(
                item, supported=trace.answer.supported, answer_text=trace.answer.text,
                included={h.index for h in trace.included}, raw_ids=raw_ids)
            relevant = set(item["relevant"])
            included_ids = [h.index for h in trace.included]
            ctx_recall = (recall_at_k(included_ids, relevant, max(len(included_ids), 1))
                          if relevant else None)
            row["runs"][cfg["key"]] = {
                "outcome": outcome,
                "why": why,
                "answer": trace.answer.text,
                "supported": trace.answer.supported,
                "included": included_ids,
                "context_recall": (round(ctx_recall, 2) if ctx_recall is not None else None),
            }
        questions.append(row)

    aggregates = {}
    for cfg in configs:
        outs = [q["runs"][cfg["key"]]["outcome"] for q in questions]
        recalls = [q["runs"][cfg["key"]]["context_recall"] for q in questions
                   if q["runs"][cfg["key"]]["context_recall"] is not None]
        aggregates[cfg["key"]] = {
            "correct": outs.count("correct"),
            "harmful": sum(outs.count(o) for o in
                           ("junk", "extraction-miss", "lost-in-assembly", "retrieval-miss")),
            "safe_abstain": (outs.count("abstain-safe")
                             + outs.count("abstain-unreachable")),
            "missed_abstain": outs.count("abstain-missed"),
            "avg_context_recall": round(sum(recalls) / len(recalls), 2),
        }

    return {
        "name": "Two configs, one golden set",
        "note": ("Every cell is a real RagPipeline.run(); outcome categories are "
                 "authored ground truth; context recall via mini_eval.recall_at_k."),
        "predict": ("config A maximizes coverage (no floor, tight budget); config B "
                    "is hardened (floor 0.12, big budget). Six questions: three "
                    "plainly answerable, one paraphrase, one out-of-scope, one "
                    "morphology trap. Which config wins — and is there a question "
                    "where both lose?"),
        "verdict": ("B is safer than A — the floor converts one junk answer into an "
                    "honest abstain — but the golden set's real finding is that "
                    "NEITHER config is shippable: the failures concentrate in ranking "
                    "quality (morphology traps, run-up chunks outranking answers), "
                    "which no budget or floor can fix. That is Chapter 6's job. "
                    "Without this table, you'd have shipped A believing it worked."),
        "chunks": [{"id": i, "text": c} for i, c in enumerate(chunks)],
        "configs": [{k: c[k] for k in ("key", "label", "detail")} for c in configs],
        "questions": questions,
        "aggregates": aggregates,
    }


def rag_upgrade_demo() -> dict:
    """Before/after for the guide-2 Ch 6 island: config B (Ch 5's hardened
    baseline) vs config C (the upgrade kit: folded vectorizer + query
    expansion + RRF fusion + coverage rerank + coverage floor, with extraction
    reusing the working query and the coverage scorer). Same golden set, same
    outcome categories — every cell computed by mini_rag."""
    chunks = chunk_paragraphs(POLICY_DOC, 40)
    synonyms = {"get my money back": "request a refund"}

    def run_b(question: str) -> dict:
        trace = RagPipeline(chunks, k=4, budget_words=200, min_score=0.12).run(question)
        raw_ids = {h.index for h in TfidfIndex(chunks).search(question, k=4)}
        return {
            "supported": trace.answer.supported, "answer": trace.answer.text,
            "included": [h.index for h in trace.included], "raw_ids": raw_ids,
        }

    def run_c(question: str) -> dict:
        index = TfidfIndex(chunks, tokenizer=fold_tokenize)
        pool = hybrid_search(index, question, synonyms=synonyms, k=4, min_coverage=0.0)
        hits = [h for h in pool if h.score >= 0.34]
        included, _ = assemble_context(hits, 200)
        variants = expand_query(question, synonyms)
        workq = (max(variants, key=lambda v: coverage_score(v, hits[0].doc))
                 if hits else question)
        # extraction with the same coverage scorer, over the working query
        best_text, best_score, best_chunk = ABSTAIN, 0.0, -1
        for ci, h in enumerate(included):
            for s in split_sentences(h.doc):
                sc = coverage_score(workq, s)
                if sc > best_score:
                    best_text, best_score, best_chunk = s, sc, ci
        supported = best_score >= 0.3
        return {
            "supported": supported,
            "answer": best_text if supported else ABSTAIN,
            "included": [h.index for h in included],
            "raw_ids": {h.index for h in pool},
        }

    configs = [
        {"key": "B", "label": "B — hardened (Ch 5)", "detail": "TF-IDF · floor 0.12 · budget 200", "run": run_b},
        {"key": "C", "label": "C — upgraded (Ch 6)", "detail": "fold + expand + RRF + coverage rerank", "run": run_c},
    ]

    questions = []
    for item in GOLDEN_SET:
        row = {"q": item["q"], "relevant": item["relevant"],
               "fact": item["fact"], "note": item.get("note", ""), "runs": {}}
        for cfg in configs:
            r = cfg["run"](item["q"])
            outcome, why = categorize_outcome(
                item, supported=r["supported"], answer_text=r["answer"],
                included=set(r["included"]), raw_ids=r["raw_ids"])
            row["runs"][cfg["key"]] = {
                "outcome": outcome, "why": why, "answer": r["answer"],
                "supported": r["supported"], "included": r["included"],
                "context_recall": (round(recall_at_k(
                    r["included"], set(item["relevant"]),
                    max(len(r["included"]), 1)), 2) if item["relevant"] else None),
            }
        questions.append(row)

    aggregates = {}
    for cfg in configs:
        outs = [q["runs"][cfg["key"]]["outcome"] for q in questions]
        recalls = [q["runs"][cfg["key"]]["context_recall"] for q in questions
                   if q["runs"][cfg["key"]]["context_recall"] is not None]
        aggregates[cfg["key"]] = {
            "correct": outs.count("correct"),
            "harmful": sum(outs.count(o) for o in
                           ("junk", "extraction-miss", "lost-in-assembly", "retrieval-miss")),
            "safe_abstain": (outs.count("abstain-safe")
                             + outs.count("abstain-unreachable")),
            "missed_abstain": outs.count("abstain-missed"),
            "avg_context_recall": round(sum(recalls) / len(recalls), 2),
        }

    return {
        "name": "The upgrade kit, judged by the same exam",
        "predict": ("config B is Chapter 5's hardened baseline; config C adds the "
                    "upgrade kit (folding, expansion, RRF, coverage rerank + floor) "
                    "and reuses the coverage scorer at answer-extraction time. Which "
                    "of the four red cells in B's column move to green — and which "
                    "failure survives every retrieval upgrade?"),
        "note": ("Config C = folded vectorizer + query expansion + RRF fusion + "
                 "coverage rerank + a coverage floor; extraction reuses the working "
                 "query and the coverage scorer. Every cell computed by mini_rag."),
        "verdict": ("The ranking upgrades fix exactly what Chapter 5 localized to "
                    "ranking: the paraphrase now finds the policy (expansion), the "
                    "morphology trap is dead (folding), and the off-topic junk became "
                    "an honest abstain (a floor in coverage units). The one residual "
                    "failure is extraction — the toy generator quoting the wrong "
                    "sentence from the right chunk. That stage's upgrade isn't more "
                    "retrieval; it's a real LLM — which is why faithfulness measurement "
                    "(guide 1, Ch 9) arrives the same day the LLM does."),
        "chunks": [{"id": i, "text": c} for i, c in enumerate(chunks)],
        "configs": [{k: c[k] for k in ("key", "label", "detail")} for c in configs],
        "questions": questions,
        "aggregates": aggregates,
    }


def budget_demo() -> dict:
    """The two budgets of a production RAG bot, for the guide-2 Ch 7 island:
    a lever grid (answer length x context chunks x model tier x cache rate).
    Cost per cell comes from mini_prod's task_cost_usd (via call_cost) and
    mini_rag.budget's cascade and cache arithmetic.
    Latency model: retrieval stages are constants; each tier's time to first token is a
    fixed overhead plus the input tokens at an assumed prefill rate, so more context
    chunks cost time as well as money; output streams at an assumed tokens/sec. All
    four numbers are assumptions, not measurements — the lesson is the structure, and
    'measure your provider' is the takeaway."""
    QPD = 10_000                      # queries/day
    SLA_MS = 2000.0                   # p95 target on total latency
    STAGES_MS = {"embed": 20.0, "search": 15.0, "rerank": 80.0}
    CHUNK_TOKENS, PROMPT_TOKENS, QUESTION_TOKENS = 300, 150, 50
    MODELS = {   # overhead_ms + input / prefill_tok_per_s = time to first token (assumed)
        "small": {"label": "small (mini-tier)", "overhead_ms": 200.0,
                  "prefill_tok_per_s": 10_000.0, "tok_per_s": 150.0, "rates": SMALL_RATES},
        "large": {"label": "large (frontier)", "overhead_ms": 400.0,
                  "prefill_tok_per_s": 5_000.0, "tok_per_s": 40.0, "rates": FRONTIER_RATES},
    }
    CASCADE_EASY = 0.7                # fraction routed to the small model

    outputs = [50, 200, 500]
    ks = [2, 4, 8]
    model_keys = ["small", "large", "cascade"]
    caches = [0.0, 0.3, 0.6]

    def cell(output: int, k: int, model: str, cache: float) -> dict:
        input_tokens = k * CHUNK_TOKENS + PROMPT_TOKENS + QUESTION_TOKENS
        stages = sum(STAGES_MS.values())

        def lat(mkey: str) -> tuple[float, float]:
            m = MODELS[mkey]
            prefill = input_tokens / m["prefill_tok_per_s"] * 1000.0
            ttft = stages + m["overhead_ms"] + prefill
            decode = output / m["tok_per_s"] * 1000.0
            return ttft, decode

        def cost(mkey: str) -> float:
            return call_cost(MODELS[mkey]["rates"], input_tokens, output)

        if model == "cascade":
            # p95 is the escalated (slow) path; cost is the blended average
            ttft, decode = lat("large")
            cost_q = cascade_cost_usd(CASCADE_EASY, cost("small"), cost("large"))
        else:
            ttft, decode = lat(model)
            cost_q = cost(model)

        eff_cost = effective_cost_usd(cost_q, cache)
        total = ttft + decode
        return {
            "output": output, "k": k, "model": model, "cache": cache,
            "input_tokens": input_tokens,
            "ttft_ms": round(ttft), "decode_ms": round(decode),
            "total_ms": round(total), "sla_ok": total <= SLA_MS,
            "cost_q": round(cost_q, 5), "eff_cost_q": round(eff_cost, 5),
            "cost_month": round(eff_cost * QPD * 30, 0),
        }

    combos = [cell(o, k, m, c) for o in outputs for k in ks
              for m in model_keys for c in caches]

    return {
        "name": "Two budgets: milliseconds and dollars",
        "note": ("Latency = retrieval stages + the model's time to first token (a fixed "
                 "overhead plus the input tokens at a prefill rate) + output tokens ÷ "
                 "tokens/sec, with assumed per-tier constants (the structure is the "
                 "lesson — measure your own provider); cost from "
                 "mini_prod.task_cost_usd. Rates are "
                 "the low-cost and the top model of two vendors' current lineups "
                 "(December 2026 price lists), 80x apart. The cache lever is a response cache: hits "
                 "affect the bill, not the p95 (misses still pay full latency). Cascade "
                 "p95 = the escalated path; cascade cost = the 70/30 blend, billed as a router that "
                 "picks the tier before any model runs (a cascade whose small model answers "
                 "first would also pay the small model on the escalated 30%)."),
        "qpd": QPD, "sla_ms": SLA_MS,
        "levers": {
            "output": outputs, "k": ks,
            "model": [{"key": "small", "label": "small (mini-tier)"},
                      {"key": "large", "label": "large (frontier)"},
                      {"key": "cascade", "label": "cascade 70/30"}],
            "cache": caches,
        },
        "defaults": {"output": 200, "k": 4, "model": "large", "cache": 0.0},
        "combos": combos,
    }


def agent_loop_demo() -> dict:
    """Four real runs of mini_agent.run_agent for the guide-2 Ch 8 island:
    the competent path (facts -> policy -> gated write), the gate holding on
    a gift card, a hallucinated tool surfaced-and-recovered, and the loop
    guard ending a stuck agent. Scripted policies, deterministic; every
    thought/action/observation below is actual loop output."""
    import mini_agent.tools as agent_tools
    from mini_agent import (run_agent, make_support_tools,
                            support_policy, confused_policy, stuck_policy)

    tools = make_support_tools()
    writes = {t.name: t.writes for t in tools}

    scenarios_spec = [
        {"key": "happy", "label": "Eligible refund",
         "goal": "Customer: please refund order 18342",
         "policy": support_policy,
         "predict": ("Three tools are available, one of which moves money. "
                     "In what order will a competent agent use them — and how "
                     "many steps until it's done?"),
         "lesson": ("Facts first (order_status), policy second (policy_lookup), and "
                    "only then the write — with the eligibility reasoning recorded in "
                    "the thoughts. The trace is the audit log.")},
        {"key": "gate", "label": "The gate holds",
         "goal": "Customer: please refund order 20117 (a gift card)",
         "policy": support_policy,
         "predict": ("The order is a gift card, and the policy says those are "
                     "non-refundable. Will start_refund get called anyway?"),
         "lesson": ("The write tool never fired: the policy checked category before "
                    "eligibility and refused with the reason. A wrong READ is free to "
                    "retry; a wrong WRITE is an incident — gate the writes.")},
        {"key": "hallucinated", "label": "Hallucinated tool",
         "goal": "Customer: what's the refund policy for order 18342?",
         "policy": confused_policy,
         "predict": ("This agent's first move is to call check_warranty — a tool "
                     "that doesn't exist. Crash, or recover?"),
         "lesson": ("The unknown tool became an observation, not an exception — and "
                    "the error message listed what IS available, so the very next step "
                    "recovered. Tool errors the model can read are a design choice.")},
        {"key": "stuck", "label": "Stuck loop",
         "goal": "Customer: please refund order 18342",
         "policy": stuck_policy,
         "predict": ("This agent re-checks the order status forever. What stops "
                     "it — and after how many steps?"),
         "lesson": ("The loop guard aborted after the same (tool, args) repeated: "
                    "no progress, only spend. Without it, max_steps is the only "
                    "backstop — and every wasted step is a paid LLM call in production.")},
    ]

    out = []
    for spec in scenarios_spec:
        agent_tools._REFUNDS_STARTED.clear()
        trace = run_agent(spec["goal"], tools, spec["policy"], max_steps=8)
        out.append({
            "key": spec["key"], "label": spec["label"], "goal": spec["goal"],
            "predict": spec["predict"], "lesson": spec["lesson"],
            "status": trace.status, "answer": trace.answer,
            "steps": [{
                "n": i + 1,
                "thought": s.thought,
                "tool": s.action.tool if s.action else None,
                "args": (", ".join(f"{k}={v!r}" for k, v in s.action.args.items())
                         if s.action else ""),
                "writes": bool(s.action and writes.get(s.action.tool, False)),
                "observation": s.observation,
            } for i, s in enumerate(trace.steps)],
        })

    return {
        "name": "One loop, four traces",
        "note": ("Every trace is real run_agent output over scripted policies — "
                 "deterministic stand-ins for the LLM in the reasoning seat. The "
                 "loop, tools, guards, and gates are exactly what production keeps."),
        "tools": [{"name": t.name, "description": t.description, "writes": t.writes}
                  for t in tools],
        "scenarios": out,
    }


def orchestra_demo() -> dict:
    """Two real run_supervisor runs for the guide-2 Ch 9 island: the triage
    day (three tickets, three specialists, clean contexts) and the sick day
    (the refund worker loops; the failure is isolated and the ticket rerouted
    to a human). Scripted router + policies — every handoff and inner step is
    actual output."""
    import mini_agent.tools as agent_tools
    from mini_agent import (run_supervisor, make_support_crew, sick_day_crew,
                            triage_router)

    def serialize(trace) -> dict:
        return {
            "status": trace.status,
            "summary": trace.summary,
            "handoffs": [{
                "n": i + 1,
                "thought": h.thought,
                "worker": h.worker,
                "goal": h.goal,
                "worker_status": h.trace.status,
                "worker_answer": h.trace.answer,
                "inner_steps": [{
                    "thought": s.thought,
                    "tool": s.action.tool if s.action else None,
                    "args": (", ".join(f"{k}={v!r}" for k, v in s.action.args.items())
                             if s.action else ""),
                    "observation": s.observation,
                } for s in h.trace.steps],
            } for i, h in enumerate(trace.handoffs)],
        }

    agent_tools._REFUNDS_STARTED.clear()
    happy = run_supervisor("Handle the queue: T1, T2, T3",
                           make_support_crew(), triage_router)
    agent_tools._REFUNDS_STARTED.clear()
    sick = run_supervisor("Handle the queue: T1, T2, T3",
                          sick_day_crew(), triage_router)

    crew = make_support_crew()
    return {
        "name": "One supervisor, three specialists",
        "note": ("Both runs are real run_supervisor output over scripted "
                 "router/policies. Expand a handoff to read the worker's inner "
                 "loop."),
        "workers": [{"name": w.name, "description": w.description,
                     "n_tools": len(w.tools)} for w in crew],
        "scenarios": [
            {"key": "triage", "label": "Triage day",
             "task": "Handle the queue: T1 (policy question) · T2 (refund request) · T3 (wants a human)",
             "predict": ("Three tickets, three specialists with different tools. "
                         "Who gets what — and does any worker ever see another "
                         "worker's ticket?"),
             "lesson": ("Each specialist ran with a clean context (only its own "
                        "ticket), least-privilege tools, and returned through the "
                        "supervisor — no worker-to-worker chatter. The supervisor's "
                        "lane plus the inner traces is the whole debugging story."),
             **serialize(happy)},
            {"key": "sickday", "label": "Sick day (failure isolation)",
             "task": "Same queue — but the refund worker is stuck in Chapter 8's loop",
             "predict": ("The refund specialist will fail (loop guard). Does the "
                         "whole queue fail with it?"),
             "lesson": ("Failure isolation: the worker's loop_detected status became "
                        "a record the router could read, the ticket was rerouted to "
                        "the front desk, and the queue still completed — degraded, "
                        "not dead. One agent's failure should cost one handoff, "
                        "never the run."),
             **serialize(sick)},
        ],
    }


def agent_demo() -> dict:
    """pass@k curves for a flaky vs a reliable agent, for the Ch 10 island. Each
    suite is 40 tasks sampled K times; pass@k rises with attempts, but pass@1 (the
    first-try success a user actually gets) tells the flaky agent's true story."""
    rng = random.Random(31)
    K = 10
    scenarios = []
    for label, p in [("Flaky agent", 0.35), ("Reliable agent", 0.80)]:
        tasks = []
        for _ in range(40):
            tp = _clamp01(p + rng.gauss(0, 0.08))           # task-level jitter
            c = sum(1 for _ in range(K) if rng.random() < tp)
            tasks.append((K, c))
        curve = [{"k": k, "pass": round(mean_pass_at_k(tasks, k), 4)} for k in range(1, K + 1)]
        scenarios.append({
            "label": label, "K": K, "n_tasks": len(tasks),
            "pass1": curve[0]["pass"], "passK": curve[-1]["pass"], "curve": curve,
        })
    return {
        "name": "pass@k: attempts vs reliability",
        "note": "pass@k rises with attempts; pass@1 is what a user gets on the first try.",
        "scenarios": scenarios,
    }


def monitoring_demo() -> dict:
    """A frozen offline metric vs a live online signal over 30 days, for the Ch 11
    island. The offline number stays flat and green (the eval set never changes);
    the online signal drifts past its guardrail after the input mix shifts — the
    failure only monitoring catches. Synthetic, seeded; no model involved."""
    rng = random.Random(23)
    days = 30
    guardrail = 0.55  # max tolerable human-override rate
    series = []
    for d in range(days):
        offline = _clamp01(0.30 + rng.gauss(0, 0.01))               # frozen set -> flat
        drift = 0.0 if d < 12 else (d - 12) * 0.025                  # shift starts ~day 12
        online = _clamp01(0.30 + drift + rng.gauss(0, 0.02))
        series.append({"day": d, "offline": round(offline, 4), "online": round(online, 4)})
    breach = next((p["day"] for p in series if p["online"] > guardrail), None)
    return {
        "name": "Offline looks fine; online drifts",
        "note": "The frozen offline eval stays flat and green; the live signal drifts past the guardrail. Only monitoring catches it.",
        "days": days,
        "guardrail": guardrail,
        "breach_day": breach,
        "ylabel": "human-override rate",
        "series": series,
    }


def latency_demo() -> dict:
    """Ch 2 latency anatomy, for the LatencyExplorer island. One served model
    under a seeded Poisson load; every cell runs mini_prod.simulate_queue and
    reports the latency *distribution* (p50/p95/p99) and whether p99 holds the
    SLA. Levers: offered load (qps), serving slots (batch width), answer length
    (sets per-request service time via mini_rag.budget). The lesson: a load spike
    breaks the tail, and the fix is concurrency — bounded by KV-cache memory, not
    chosen freely. Service time is a stated first-principles estimate; the shape
    (capacity = slots / service_ms) is the transferable part."""
    PARAMS_B = 8.0            # an 8B-class served model
    INPUT_TOKENS = 1500      # RAG-ish prompt: retrieved chunks + question
    SECONDS = 60             # simulated window (the queue is seeded + deterministic)
    SLA_MS = 2000.0          # p99 target
    SEED = 11

    loads = [1, 3, 6]                 # qps — 6 is the promo spike on a ~10K/day bot
    servers = [1, 2, 4, 8]            # concurrent batch slots
    outputs = [120, 200, 400]         # answer length (tokens)

    def cell(qps: int, slots: int, output: int) -> dict:
        service = request_service_ms(params_b=PARAMS_B, input_tokens=INPUT_TOKENS,
                                     output_tokens=output)
        arrivals = poisson_arrivals(rate_qps=qps, seconds=SECONDS, seed=SEED)
        s = latency_summary(simulate_queue(arrivals, servers=slots, service_ms=service))
        capacity = slots * 1000.0 / service          # qps this config can sustain
        return {
            "qps": qps, "servers": slots, "output": output,
            "service_ms": round(service),
            "capacity_qps": round(capacity, 1),
            "overloaded": qps > capacity,
            "p50": round(s["p50"]), "p95": round(s["p95"]), "p99": round(s["p99"]),
            "max": round(s["max"]), "sla_ok": s["p99"] <= SLA_MS,
        }

    combos = [cell(q, s, o) for q in loads for s in servers for o in outputs]
    return {
        "name": "Latency is a distribution under load",
        "note": ("Per-request service time is prefill+decode from mini_rag.budget "
                 "(8B-class, stated estimate); the queue is mini_prod.simulate_queue "
                 "over a 60s seeded Poisson stream. Capacity = slots / service_ms — "
                 "when offered load exceeds it the *wait* dominates the tail and p99 "
                 "grows without bound. More slots is the lever; KV-cache memory is the "
                 "ceiling on slots."),
        "sla_ms": SLA_MS, "seconds": SECONDS, "params_b": PARAMS_B,
        "input_tokens": INPUT_TOKENS,
        "levers": {"qps": loads, "servers": servers, "output": outputs},
        "defaults": {"qps": 6, "servers": 2, "output": 200},   # the broken promo config
        "combos": combos,
    }


def cascade_demo() -> dict:
    """Ch 4 cost engineering, for the CascadeExplorer island. A labelled synthetic
    of 600 queries (clearly simulated — no fabricated model text): the cheap model
    is reliable on easy queries and shaky on hard ones; the frontier model is
    reliable on both. Two routing signals — a *calibrated* confidence (tracks
    correctness) and a *miscalibrated* one (uniform, uncorrelated) — are swept
    across thresholds with mini_prod.cascade_sweep. The lesson: a cascade saves
    money only when the routing signal is calibrated; miscalibrated, every dollar
    saved costs accuracy on exactly the hard queries."""
    rng = random.Random(23)
    n = 600
    INPUT, OUTPUT = 1500, 200
    cost_easy = call_cost(SMALL_RATES, INPUT, OUTPUT)
    cost_hard = call_cost(FRONTIER_RATES, INPUT, OUTPUT)
    QPD = 10_000

    cheap_correct, hard_correct, conf_cal, conf_mis = [], [], [], []
    for _ in range(n):
        easy = rng.random() < 0.65
        c_ok = 1 if ((easy and rng.random() < 0.97)
                     or (not easy and rng.random() < 0.25)) else 0
        h_ok = 1 if rng.random() < 0.97 else 0
        cheap_correct.append(c_ok)
        hard_correct.append(h_ok)
        # calibrated: confidence high exactly when the cheap model is right
        mu = 0.85 if c_ok else 0.45
        conf_cal.append(round(_clamp01(rng.gauss(mu, 0.10)), 3))
        # miscalibrated: uniform, uncorrelated with correctness
        conf_mis.append(round(rng.random(), 3))

    thresholds = [round(0.1 * i, 1) for i in range(11)]      # 0.0 .. 1.0
    common = dict(cheap_correct=cheap_correct, hard_correct=hard_correct,
                  cost_easy=cost_easy, cost_hard=cost_hard, thresholds=thresholds)

    def pack(rows: list[dict]) -> list[dict]:
        return [{"threshold": r["threshold"],
                 "easy_fraction": round(r["easy_fraction"], 3),
                 "accuracy": round(r["accuracy"], 3),
                 "cost_q": round(r["cost_q"], 5),
                 "cost_month": round(r["cost_q"] * QPD * 30, 0),
                 "escalation_precision": round(r["escalation_precision"], 3)}
                for r in rows]

    base = baseline(cheap_correct=cheap_correct, hard_correct=hard_correct,
                    cost_easy=cost_easy, cost_hard=cost_hard)
    base_packed = {k: {"accuracy": round(v["accuracy"], 3),
                       "cost_q": round(v["cost_q"], 5),
                       "cost_month": round(v["cost_q"] * QPD * 30, 0)}
                   for k, v in base.items()}

    return {
        "name": "A cascade is only as good as its routing signal",
        "note": ("600 simulated labelled queries (no fabricated model output): cheap "
                 "model ~97% on easy / ~25% on hard, frontier ~97% on both. Costs from "
                 "mini_prod.task_cost_usd at the low-cost and the top model of two "
                 "vendors' current lineups (December 2026 price lists, 80x apart); the routed "
                 "system credits the cheap model on kept queries and the frontier on "
                 "escalated ones. Calibrated confidence tracks correctness; "
                 "miscalibrated is uniform noise. Read the gap between the two."),
        "qpd": QPD, "cost_easy": round(cost_easy, 5), "cost_hard": round(cost_hard, 5),
        "baseline": base_packed,
        "thresholds": thresholds,
        "calibrated": pack(cascade_sweep(confidences=conf_cal, **common)),
        "miscalibrated": pack(cascade_sweep(confidences=conf_mis, **common)),
        "default_threshold": 0.6,
        "agent_loop": agent_loop_costs(),
    }


def agent_loop_costs() -> dict:
    """What one agent task costs at frontier rates as turns, caching and reasoning vary.

    An agent re-sends its whole context every turn: a 6,000-token system prompt with tool
    definitions, then per turn a 1,500-token tool result in and a 300-token tool call out.
    Rows cross turns {1, 10, 30} x prompt cache {off, on} x reasoning {0, 3,000} tokens per
    turn (reasoning not carried into later turns). Computed by mini_prod.agent_loop_calls and
    cost_breakdown_usd.

    Examples
    --------
    >>> rows = agent_loop_costs()["rows"]
    >>> [r for r in rows if r["turns"] == 1 and not r["cached"] and r["reasoning"] == 0][0]["usd"]
    0.072
    """
    shape = dict(system_tokens=6000, step_input_tokens=1500, step_output_tokens=300)
    rows = []
    for turns in (1, 10, 30):
        for cached in (False, True):
            for reasoning in (0, 3000):
                calls = agent_loop_calls(turns=turns, reasoning_tokens=reasoning,
                                         cached=cached, **shape)
                lines = cost_breakdown_usd(calls, FRONTIER_RATES)
                rows.append({
                    "turns": turns, "cached": cached, "reasoning": reasoning,
                    "prompt_tokens": sum(c.prompt_tokens for c in calls),
                    "usd": round(lines["total"], 4),
                    "usd_input_side": round(lines["input"] + lines["cache_read"]
                                            + lines["cache_write"], 4),
                    "usd_reasoning": round(lines["reasoning"], 4),
                })
    note = ("Computed by mini_prod.agent_loop_calls and task_cost_usd at the frontier-tier "
            "demo rates; the loop shape is assumed, not measured. No island renders this table: "
            "it is the source of Chapter 4's agent-loop token and cost figures.")
    return {"note": note, "shape": shape, "rates": "frontier tier", "rows": rows}


def trace_demo() -> dict:
    """Ch 5 observability, for the SpanWaterfallExplorer island. One support-bot
    request as a span tree built with mini_prod.trace; the island reads the waterfall
    rows plus the self-time rollup by stage. The lesson a trace teaches that a metric
    can't: *where* in this one request the time went — generate (decode) dominates,
    and within retrieve, rerank is the hotspot. Times are stated estimates consistent
    with Chapter 2's arithmetic, not a measurement."""
    root = Span("request", 0, 868, {"stage": "request"}, children=[
        Span("retrieve", 8, 120, {"stage": "retrieve"}, children=[
            Span("embed", 8, 30, {"stage": "retrieve"}),
            Span("search", 30, 48, {"stage": "retrieve"}),
            Span("rerank", 48, 120, {"stage": "retrieve"}),
        ]),
        Span("generate", 120, 868, {"stage": "generate"}),
    ])
    total = total_duration_ms(root)
    roll = rollup_by_attribute(root, "stage")
    slow = slowest_span(root)
    return {
        "name": "One request, span by span",
        "note": ("A trace is a tree of timed spans carrying attributes (built here with "
                 "mini_prod.trace, from span durations set by hand to be plausible, not "
                 "measured). Self-time — a span's own work, excluding children — "
                 "is where the time actually went: generate (decode) is ~86% of this "
                 "request, and inside retrieve, rerank dwarfs embed and search. A latency "
                 "metric gives you the 868ms total; only the trace tells you which stage "
                 "to optimize."),
        "total_ms": round(total),
        "rows": span_rows(root),
        "rollup": [{"stage": k, "ms": round(v), "pct": round(100 * v / total)}
                   for k, v in sorted(roll.items(), key=lambda kv: -kv[1])],
        "slowest": {"name": slow.name, "self_ms": round(self_time_ms(slow))},
    }


def drift_demo() -> dict:
    """Ch 7 drift, reusing guide-1's DriftMonitorExplorer contract (offline vs online
    series, a guardrail, a breach day). A frozen offline groundedness score stays flat
    and green all month; the live signal decays after the help center is reorganized
    (Chapter 0's second failure) and breaches the guardrail. The breach day is found by
    mini_prod.slo_breach_index on the rolling mean — the alert a drift monitor fires
    that the offline dashboard never shows. The island scales its y axis to the data."""
    rng = random.Random(31)
    days = 30
    guardrail = 0.70
    shift_day = 11            # the corpus reorg lands here
    offline, online_raw = [], []
    for d in range(days):
        offline.append(round(_clamp01(0.78 + rng.gauss(0, 0.004)), 3))   # frozen set: flat
        decay = 0.0 if d <= shift_day else (d - shift_day) * 0.013
        online_raw.append(_clamp01(0.78 - decay + rng.gauss(0, 0.012)))
    online_smooth = rolling_mean(online_raw, 3)
    breach = slo_breach_index(online_raw, guardrail=guardrail, window=3, above=False)
    series = [{"day": d, "offline": offline[d], "online": round(online_smooth[d], 3)}
              for d in range(days)]
    return {
        "name": "Drift: the frozen set can't see it",
        "note": ("Offline groundedness (a frozen eval set) is flat and green all month. "
                 "The live signal decays after the corpus shifts and the 3-day rolling "
                 "mean breaches the 0.70 guardrail — detected by mini_prod.slo_breach_index. "
                 "No single deploy explains it; only a rolling measurement against live "
                 "traffic catches the slow failure."),
        "days": days, "guardrail": guardrail, "breach_day": breach,
        "ylabel": "groundedness (judge score)",
        "series": series,
    }


def break_even_demo() -> dict:
    """Ch 10 self-host vs API, for the BreakEvenExplorer island. The crossover volume
    where a fixed monthly GPU cost (self-host) equals the per-query API bill, via
    mini_rag.budget.break_even_queries_per_day. Levers: GPU tier ($/mo), API rate
    ($/query), daily volume. The arithmetic is necessary but not sufficient — the
    chapter's whole point is that latency, data residency, and the ops burden of
    running your own serving stack often decide before the crossover does.

    The two API rates are the bot's query (1,500 tokens in, 200 out) priced by
    mini_prod.task_cost_usd at the low-cost and the top tier, the same rates as
    cascade_demo. The GPU tiers are illustrative monthly costs, not quotes."""
    INPUT, OUTPUT = 1500, 200
    gpus = [1500, 3000, 6000]           # $/month, illustrative self-hosted GPU tiers
    api_rates = [round(call_cost(SMALL_RATES, INPUT, OUTPUT), 6),
                 round(call_cost(FRONTIER_RATES, INPUT, OUTPUT), 6)]   # $/query
    api_rate_labels = ["low-cost tier", "frontier tier"]
    volumes = [2000, 10000, 50000]      # queries/day

    def cell(gpu: int, api_q: float, vol: int) -> dict:
        crossover = break_even_queries_per_day(gpu, api_q)
        api_month = api_q * vol * 30
        if math.isclose(api_month, gpu, rel_tol=1e-9):
            cheaper = "tie"             # the same bill: the non-cost factors decide
        else:
            cheaper = "self-host" if api_month > gpu else "api"
        return {
            "gpu": gpu, "api_rate": api_q, "vol": vol,
            "crossover_qpd": round(crossover),
            "api_month": round(api_month),
            "self_month": gpu,
            "cheaper": cheaper,
        }

    combos = [cell(g, a, v) for g in gpus for a in api_rates for v in volumes]
    return {
        "name": "Self-host vs API: the break-even",
        "note": ("Crossover = monthly GPU cost ÷ 30 ÷ API cost-per-query "
                 "(mini_rag.budget.break_even_queries_per_day): below it the API is "
                 "cheaper, above it self-hosting is. But near the line the monthly "
                 "difference is small next to the cost of running your own serving "
                 "stack — and latency or data-residency requirements can decide it "
                 "before volume does. The number is necessary, not sufficient. API rates: "
                 "the bot's query at the low-cost and the top model of two vendors' current "
                 "lineups (December 2026 price lists). Comparing against the top tier assumes "
                 "your self-hosted model does the job as well as that model; the like-for-like "
                 "rate is the hosted price of the open model you would run. GPU costs are "
                 "illustrative, not quotes."),
        "levers": {"gpu": gpus, "api_rate": api_rates, "api_rate_labels": api_rate_labels,
                   "vol": volumes},
        "defaults": {"gpu": 3000, "api_rate": api_rates[1], "vol": 10000},
        "combos": combos,
    }


# ---- Agent Engineering (guide 6): mini_harness demos ---------------------------------------------
# Every number below is computed by mini_harness over the authored worlds in
# mini_harness.scenarios; tokens are its declared proxy (mini_harness.tokens), so the demos compare
# quantities with each other and never claim a vendor's count.

# The charts stack six groups of mini_harness.ROLES. Each group keeps one site series token
# (--series-N, Okabe-Ito) in every demo; slots 4 (yellow) and 8 (ink) are left out because they
# fail the categorical lightness and chroma checks on the light page.
_ROLE_GROUPS = [
    ("instructions", "instructions", ("system",), 1),
    ("tools", "tool definitions", ("tools",), 2),
    ("memory", "memory and retrieved text", ("memory",), 3),
    ("conversation", "conversation", ("user", "assistant"), 5),
    ("tool_io", "tool calls and results", ("tool_call", "tool_result"), 6),
    ("summary", "summary", ("summary",), 7),
]


def _group_roles(scenarios: list[dict]) -> list[dict]:
    """Replace each point's per-role tokens with per-group tokens; return the groups present.

    Raises ValueError if a point holds a role no group covers, or if the groups do not add up
    to the point's total.

    >>> scs = [{"points": [{"by_role": {"system": 5, "user": 2, "assistant": 1}, "total": 8}]}]
    >>> [g["key"] for g in _group_roles(scs)], scs[0]["points"][0]["by_role"]
    (['instructions', 'conversation'], {'instructions': 5, 'conversation': 3})
    """
    covered = {r for _, _, members, _ in _ROLE_GROUPS for r in members}
    present = set()
    for sc in scenarios:
        for p in sc["points"]:
            stray = {r for r, n in p["by_role"].items() if n and r not in covered}
            if stray:
                raise ValueError(f"roles {sorted(stray)} are in no chart group")
            grouped = {key: sum(p["by_role"].get(r, 0) for r in members)
                       for key, _, members, _ in _ROLE_GROUPS}
            if sum(grouped.values()) != p["total"]:
                raise ValueError(f"groups sum to {sum(grouped.values())}, total is {p['total']}")
            present |= {k for k, n in grouped.items() if n}
            p["by_role"] = grouped
    groups = [{"key": key, "label": label, "roles": list(members), "series": slot}
              for key, label, members, slot in _ROLE_GROUPS if key in present]
    keys = [g["key"] for g in groups]
    for sc in scenarios:
        for p in sc["points"]:
            p["by_role"] = {k: p["by_role"][k] for k in keys}
    return groups


def _pct(part: float, whole: float) -> float:
    """``part`` as a percentage of ``whole``, to one decimal; 0.0 when ``whole`` is 0.

    >>> _pct(1, 3), _pct(5, 0)
    (33.3, 0.0)
    """
    return round(100 * part / whole, 1) if whole else 0.0


def _stat(label: str, value: float, unit: str = "tokens") -> dict:
    """One stat tile for ContextBudgetExplorer.

    >>> _stat("peak context", 1934)
    {'label': 'peak context', 'value': 1934, 'unit': 'tokens'}
    """
    return {"label": label, "value": value, "unit": unit}


def _claim(holds: bool, claim: str) -> None:
    """Refuse to write a lesson whose claim the computed numbers do not support.

    >>> _claim(2 > 1, "two exceeds one")
    >>> _claim(1 > 2, "one exceeds two")
    Traceback (most recent call last):
    ...
    ValueError: demo lesson no longer matches the computed data: one exceeds two
    """
    if not holds:
        raise ValueError(f"demo lesson no longer matches the computed data: {claim}")


def context_demo() -> dict:
    """Ch 2 context engineering, for the ContextBudgetExplorer island.

    The first eight turns of scenarios.support_session, assembled three ways with
    mini_harness.assemble: stable-first (instructions, all eighteen tool definitions, history,
    then the per-turn clock and retrieved snippet), volatile-first (the clock and snippet lead),
    and stable-first with tool search (one search_tools definition in the prefix; each needed
    definition is loaded as a tool result). The overlay is cached_prefix_tokens against the
    previous turn.

    Examples
    --------
    >>> [s["key"] for s in context_demo()["scenarios"]]
    ['stable', 'volatile', 'search']
    """
    from mini_harness import Segment

    turns = harness_world.support_session()[:8]
    catalog = harness_world.support_catalog()
    budget = 4000
    system = [Segment("system", harness_world.SESSION_INSTRUCTIONS, name="instructions")]
    all_tools = [Segment("tools", s.definition(), name=s.name) for s in catalog.specs]
    search_spec = catalog.search_tool()
    search_only = [Segment("tools", search_spec.definition(), name=search_spec.name)]
    stable_order = ["system", "tools", "history", "volatile"]
    modes = [
        ("stable", "Stable first", stable_order, all_tools, False),
        ("volatile", "Volatile first", ["volatile", "system", "tools", "history"], all_tools,
         False),
        ("search", "Stable first + tool search", stable_order, search_only, True),
    ]
    scenarios, totals = [], {}
    for key, label, order, tools, search in modes:
        history, previous, points = [], (), []
        loaded = set() if search else None
        for t, turn in enumerate(turns, start=1):
            segs, found = harness_world.turn_history(t, turn, catalog if search else None, loaded)
            history += segs
            slots = {"system": system, "tools": tools, "history": history,
                     "volatile": harness_world.turn_volatile(t)}
            ctx = assemble(slots, order, budget)
            cached = cached_prefix_tokens(previous, ctx)
            previous = ctx.segments
            points.append({"x": t, "by_role": ctx.by_role(), "total": ctx.total, "overlay": cached,
                           "event": (f"loaded {', '.join(found)} through search_tools"
                                     if found else "")})
        sent = sum(p["total"] for p in points)
        cached_sum = sum(p["overlay"] for p in points)
        tool_tokens = sum(s.tokens for s in tools)
        totals[key] = {"sent": sent, "cached": cached_sum, "tools": tool_tokens,
                       "share": _pct(cached_sum, sent)}
        scenarios.append({
            "key": key, "label": label, "order": order, "status": "complete", "points": points,
            "stats": [_stat("input over 8 turns", sent), _stat("served from the cache", cached_sum),
                      _stat("cached share", _pct(cached_sum, sent), "%"),
                      _stat("tool definitions per call", tool_tokens)],
        })
    st, vo, se = totals["stable"], totals["volatile"], totals["search"]
    stable_pts = scenarios[0]["points"]
    tail = [sum(seg.tokens for seg in harness_world.turn_volatile(t)) for t in range(1, 9)]
    _claim(all(stable_pts[i]["overlay"] == stable_pts[i - 1]["total"] - tail[i - 1]
               for i in range(1, 8)), "stable-first caches all but the previous volatile tail")
    _claim(vo["cached"] == 0, "volatile-first caches nothing")
    _claim(se["sent"] < st["sent"] and se["share"] > 50, "tool search sends less, mostly cached")
    lessons = {
        "stable": (f"Instructions and tool definitions come first and never change; each turn "
                   f"appends to the history and puts the clock and the retrieved snippet last. "
                   f"From turn 2 on, everything the previous turn sent except its volatile tail "
                   f"is a cached prefix: {st['share']}% of the {st['sent']:,} input tokens over "
                   f"eight turns."),
        "volatile": (f"The same segments, but the clock line leads. It changes every turn, so the "
                     f"first segment never matches the previous call's and nothing is cached: "
                     f"{vo['cached']} of {vo['sent']:,} input tokens. One line in the wrong place "
                     f"cost the whole prefix."),
        "search": (f"Only the search tool's definition ({se['tools']} tokens) sits in the prefix, "
                   f"instead of all eighteen ({st['tools']:,} tokens). Each definition the session "
                   f"needs is loaded by a search_tools call and appended to the history as a tool "
                   f"result, so the prefix stays stable. Input over eight turns falls from "
                   f"{st['sent']:,} to {se['sent']:,} tokens, and {se['share']}% is still cached."),
    }
    for sc in scenarios:
        sc["lesson"] = lessons[sc["key"]]
    roles = _group_roles(scenarios)
    return {
        "name": "Context assembly: what the cache can reuse",
        "note": ("Computed by mini_harness: context.assemble builds each turn's context in the "
                 "stated slot order, and context.cached_prefix_tokens counts the tokens in the "
                 "longest run of identical leading segments shared with the previous turn, a "
                 "generic model of a prefix cache (real caches match tokens, need a minimum "
                 "length and expire). Tokens are mini_harness.tokens.count_tokens, a declared "
                 "proxy: compare the three orders with each other, not with any vendor's counts. "
                 "Authored: the session (scenarios.support_session, first eight turns), the "
                 "eighteen tool definitions, the clock and retrieved lines, the search queries "
                 "(scenarios.SEARCH_QUERIES, chosen so each search finds its tool first; a real "
                 "search can miss and cost extra calls), and this text. Assumed: one call per "
                 "turn and a 4,000-token budget."),
        "predict": ("The same eight turns are assembled three ways. Which order lets the cache "
                    "serve the most input, and what does putting a one-line clock first cost?"),
        "unit": "turn", "budget": budget, "overlay_label": "cached prefix",
        "roles": roles, "scenarios": scenarios,
    }


def compaction_demo() -> dict:
    """Ch 3 compaction, for the ContextBudgetExplorer island.

    mini_harness.simulate_session runs the sixteen-turn scenarios.support_session under the four
    policies (none, clear, compact, compact+memory) with a 2,500-token budget, a trigger at 80%,
    and two tool results (clear) or two turns (compact) kept verbatim. Each scenario carries its
    per-turn tokens by role, the cached prefix, every event, and where each planted fact is at
    the end.

    Examples
    --------
    >>> [s["status"] for s in compaction_demo()["scenarios"]]
    ['overflow', 'complete', 'complete', 'complete']
    """
    budget, trigger, keep_results, keep_turns = 2500, 0.8, 2, 2
    prefix = harness_world.session_prefix()
    turns = harness_world.support_session()
    labels = {"none": "No policy", "clear": "Clear tool results", "compact": "Compact",
              "compact+memory": "Compact + memory"}
    runs = {p: simulate_session(turns, budget, p, prefix=prefix, facts=harness_world.SESSION_FACTS,
                                trigger=trigger, keep_last_results=keep_results,
                                keep_last_turns=keep_turns)
            for p in POLICIES}
    scenarios = []
    for policy, r in runs.items():
        events = {e.turn: e.detail for e in r.events}
        points = [{"x": rec.turn, "by_role": rec.by_role, "total": rec.total,
                   "overlay": rec.cached, "event": events.get(rec.turn, "")} for rec in r.records]
        sendable = [rec for rec in r.records if rec.total <= budget]
        sent = sum(rec.total for rec in sendable)
        cached = sum(rec.cached for rec in sendable)
        status_note = (f"Overflowed at turn {r.overflow_turn}: the context ({r.peak:,} tokens) is "
                       f"over the {budget:,}-token budget, so no call can send it."
                       if r.overflowed else f"Completed all {len(turns)} turns.")
        scenario = {
            "key": policy, "label": labels[policy], "status": r.status,
            "status_note": status_note, "points": points,
            "stats": [_stat("peak context", r.peak), _stat("last context", r.records[-1].total),
                      _stat("clearing or compaction events", len(r.events), ""),
                      _stat("turns completed", len(sendable), f"of {len(turns)}"),
                      _stat("input sent", sent),
                      _stat("cached share", _pct(cached, sent), "%")],
            "facts": [{"id": fid, "label": harness_world.SESSION_FACT_LABELS[fid],
                       "where": r.facts[fid],
                       **({"recall_tokens": r.recall_tokens[fid]}
                          if fid in r.recall_tokens else {})}
                      for fid in harness_world.SESSION_FACTS],
        }
        if r.overflowed:
            scenario["facts_note"] = (f"Every fact is still in the context at turn "
                                      f"{r.overflow_turn}, but that context cannot be sent: the "
                                      "session stops there.")
        scenarios.append(scenario)
    none, clear, comp, mem = (runs[p] for p in POLICIES)
    clear_freed = [e.tokens_before - e.tokens_after for e in clear.events]
    lost = [f for f, where in comp.facts.items() if where == "lost"]
    kept = [f for f, where in comp.facts.items() if where == "context"]
    texts = [x for turn in turns
             for x in (turn.user, turn.assistant, *(ex.result for ex in turn.exchanges))]
    marked = {f for f, fact in harness_world.SESSION_FACTS.items()
              if any(line.strip().startswith(MARKERS) and fact in line
                     for text in texts for line in text.splitlines())}
    trigger_at = trigger * budget
    stuck_from = next(rec.turn for rec in clear.records
                      if all(r2.total > trigger_at for r2 in clear.records[rec.turn - 1:]))
    remembered = [f for f, where in mem.facts.items() if where == "memory"]
    mem_lost = [f for f, where in mem.facts.items() if where == "lost"]
    recall = [mem.recall_tokens[f] for f in remembered]
    compacted_at = mem.events[0].turn
    _claim(sorted(mem.recall_tokens) == sorted(remembered), "a read cost for each fact in memory")
    _claim([rec.total for rec in mem.records[compacted_at:]]
           == [rec.total for rec in comp.records[compacted_at:]],
           "after the compaction, compact+memory's totals equal compact's: no note is read back")
    _claim(none.overflowed and all(v == "context" for v in none.facts.values()),
           "none keeps every fact and overflows")
    _claim(sorted(f for f, w_ in clear.facts.items() if w_ == "refetch") == ["lamp_days",
           "wh_ticket"] and all(w_ in ("context", "refetch") for w_ in clear.facts.values()),
           "clear loses nothing; two facts are refetchable")
    _claim(set(kept) == marked and len(lost) == 4, "compact keeps exactly the marked facts")
    _claim(len(remembered) == 2 and len(mem_lost) == 2, "memory recovers two, loses two")
    _claim(len(comp.events) == 1 and len(mem.events) == 1, "one compaction each")
    lessons = {
        "none": (f"Appending everything keeps every fact, until turn {none.overflow_turn}, when "
                 f"the context reaches {none.peak:,} tokens, over the {budget:,}-token budget. No "
                 "call can send it, so the session stops there."),
        "clear": (f"Clearing fired {len(clear.events)} times (turns "
                  f"{', '.join(str(e.turn) for e in clear.events)}), freeing "
                  f"{', '.join(f'{n:,}' for n in clear_freed)} tokens. Older tool results became "
                  "placeholders that name the tool and say it can be called again, so nothing "
                  "was summarized away: the two facts that lived only in tool results can be "
                  "fetched again, and every other fact is still in the context. Each clearing "
                  "rewrote the history and cut the cached prefix. The later ones freed little: "
                  f"from turn {stuck_from} on, the context stays above the "
                  f"{int(trigger_at):,}-token trigger with nothing left to clear, held there by "
                  "the conversation and the placeholders themselves."),
        "compact": (f"At turn {comp.events[0].turn} one compaction replaced the older turns with "
                    f"a summary that keeps only marked lines, freeing "
                    f"{comp.events[0].tokens_before - comp.events[0].tokens_after:,} tokens. The "
                    f"{len(kept)} marked facts survive; the {len(lost)} unmarked ones, two from "
                    "the customer's messages and two from tool results, are gone."),
        "compact+memory": ("The same compaction, but the agent wrote two notes to memory as it "
                           "went (each write is a tool call in the context, which is why this "
                           f"run peaks at {mem.peak:,} tokens against {comp.peak:,}). The two "
                           "noted facts are recoverable from memory, by reads of "
                           f"{' and '.join(map(str, recall))} tokens; this simulation never "
                           "makes those reads, so after the compaction its totals match plain "
                           "compaction's turn for turn. The two facts it never wrote down are "
                           "lost. Memory keeps what the agent chose to keep."),
    }
    for sc in scenarios:
        sc["lesson"] = lessons[sc["key"]]
    roles = _group_roles(scenarios)
    return {
        "name": "Four ways to stay under budget",
        "note": ("Computed by mini_harness.compaction.simulate_session over "
                 "scenarios.support_session: sixteen authored turns with seven planted facts. "
                 f"Each policy acts once a turn's context passes {int(trigger * 100)}% of the "
                 f"{budget:,}-token budget: clear keeps the last {keep_results} tool results, "
                 f"compact and compact+memory keep the last {keep_turns} turns. The summarizer is "
                 "scripted (compaction.extractive_summary keeps only lines marked FACT:, "
                 "DECISION: or TODO:), so the loss is visible and certain; a model's summary "
                 "would keep some unmarked details and could drop marked ones. Memory notes are "
                 "written but never read back: a fact in memory is one a read would recover, at "
                 "the token cost shown beside it, which the per-turn totals do not include. The "
                 "overlay is the cached prefix against the previous turn. Tokens are the "
                 "package's proxy. Authored: the session, the facts and their labels, and this "
                 "text."),
        "predict": ("Sixteen turns, a 2,500-token budget, and seven planted facts. Which "
                    "policies finish the session, and which facts can each one still recover at "
                    "the end?"),
        "unit": "turn", "budget": budget, "overlay_label": "cached prefix",
        "fact_places": {"context": "in the context", "memory": "in memory; a read would recover "
                        "it", "refetch": "cleared; the placeholder says how to fetch it again",
                        "lost": "gone"},
        "roles": roles, "scenarios": scenarios,
    }


def isolation_demo() -> dict:
    """Ch 7 sub-agents, for the ContextBudgetExplorer island.

    mini_harness.compare_isolation on two tasks: researching three suppliers' return terms (each
    subtask reads two long documents) and looking up three orders (one short call each). Each is
    shown inline and delegated: the bars are the parent's context at every call of the run, the
    overlay the working sub-agent's own context.

    Examples
    --------
    >>> [s["key"] for s in isolation_demo()["scenarios"]]
    ['research_inline', 'research_delegated', 'lookup_inline', 'lookup_delegated']
    """
    w = harness_world
    reports = {
        "research": compare_isolation(w.SUPPLIER_GOAL, w.supplier_subtasks(),
                                      parent_instructions=w.PARENT_INSTRUCTIONS,
                                      subagent_instructions=w.SUBAGENT_INSTRUCTIONS),
        "lookup": compare_isolation(w.LOOKUP_GOAL, w.order_lookup_subtasks(),
                                    parent_instructions=w.LOOKUP_PARENT_INSTRUCTIONS,
                                    subagent_instructions=w.LOOKUP_SUBAGENT_INSTRUCTIONS),
    }

    def points(calls, results) -> list[dict]:
        by_name = {r.name: r for r in results}
        out, previous = [], "parent"
        for i, p in enumerate(calls, start=1):
            event = ""
            if p.who != "parent" and p.who != previous:
                event = f"{p.who} starts in a fresh context"
            elif p.who == "parent" and previous != "parent":
                r = by_name[previous]
                event = (f"{previous} returns {r.tokens_returned} tokens; its own context reached "
                         f"{r.tokens_inside}")
            out.append({"x": i, "who": p.who, "by_role": p.parent, "total": p.parent_total,
                        "overlay": None if p.who == "parent" else p.own_total, "event": event})
            previous = p.who
        return out

    labels = {"research": "Research three suppliers", "lookup": "Look up three orders"}
    scenarios = []
    for task, rep in reports.items():
        n_sub = len(rep.results)
        scenarios.append({
            "key": f"{task}_inline", "label": f"{labels[task]}: inline", "status": "complete",
            "points": points(rep.inline, []),
            "stats": [_stat("parent's peak context", rep.inline_peak),
                      _stat("tokens across all contexts", rep.inline_total),
                      _stat("input processed", rep.inline_processed),
                      _stat("contexts", 1, "")],
        })
        scenarios.append({
            "key": f"{task}_delegated", "label": f"{labels[task]}: delegated", "status": "complete",
            "points": points(rep.delegated, rep.results),
            "stats": [_stat("parent's peak context", rep.delegated_parent_peak),
                      _stat("tokens across all contexts", rep.delegated_total),
                      _stat("input processed", rep.delegated_processed),
                      _stat("contexts", 1 + n_sub, "")],
            "results": [{"name": r.name, "tokens_inside": r.tokens_inside,
                         "tokens_processed": r.tokens_processed,
                         "tokens_returned": r.tokens_returned, "returned": r.returned}
                        for r in rep.results],
        })
    res, look = reports["research"], reports["lookup"]
    _claim(res.delegated_parent_peak < res.inline_peak and res.delegated_total > res.inline_total
           and res.delegated_processed < res.inline_processed, "research: the three directions")
    _claim(look.delegated_parent_peak > look.inline_peak
           and look.delegated_total > look.inline_total
           and look.delegated_processed > look.inline_processed, "lookups: worse on every measure")
    returned = sum(r.tokens_returned for r in res.results)
    drop = round(100 * (1 - res.delegated_parent_peak / res.inline_peak))
    lessons = {
        "research_inline": (f"Every document the research reads lands in the parent's context "
                            f"and stays: by its final call the parent reads {res.inline_peak:,} "
                            f"tokens, and over its {len(res.inline)} calls it processes "
                            f"{res.inline_processed:,}."),
        "research_delegated": (f"Each supplier is researched in a fresh context, and the parent "
                               f"receives only three short FACT replies ({returned} tokens in "
                               f"all). Its peak falls from {res.inline_peak:,} to "
                               f"{res.delegated_parent_peak:,} tokens ({drop}% less). Tokens "
                               f"across all contexts rise from {res.inline_total:,} to "
                               f"{res.delegated_total:,}: each sub-agent pays again for its own "
                               f"instructions and tool definitions. Input processed falls here, "
                               f"from {res.inline_processed:,} to {res.delegated_processed:,}, "
                               "because the parent no longer re-reads the documents on every "
                               "later call."),
        "lookup_inline": (f"Three one-call lookups with short results: inline, the parent's "
                          f"context peaks at {look.inline_peak:,} tokens and it processes "
                          f"{look.inline_processed:,} over {len(look.inline)} calls."),
        "lookup_delegated": (f"Delegating them costs more on every measure: the parent peaks at "
                             f"{look.delegated_parent_peak:,} (against {look.inline_peak:,}), "
                             f"tokens across contexts rise from {look.inline_total:,} to "
                             f"{look.delegated_total:,}, and input processed from "
                             f"{look.inline_processed:,} to {look.delegated_processed:,}. A fresh "
                             "context pays for itself only when the work would otherwise flood "
                             "the parent."),
    }
    for sc in scenarios:
        sc["lesson"] = lessons[sc["key"]]
    roles = _group_roles(scenarios)
    return {
        "name": "Inline or delegated: the parent's context against the total",
        "note": ("Computed by mini_harness.subagents.compare_isolation. The bars are the parent's "
                 "context at each call of the run, sub-agent calls included (the parent's "
                 "context does not change while a sub-agent works); the overlay is the working "
                 "sub-agent's own context. Tokens across all contexts sums each context's size at "
                 "its last call; input processed sums the context every call read, with no "
                 "caching. Assumed: the same scripted work (scenarios.research_policy, "
                 "scenarios.lookup_policy) is done either way; a real sub-agent may explore more "
                 "or less, which changes every number. Authored: the supplier documents, the "
                 "orders, the instructions and this text. Tokens are the package's proxy."),
        "predict": ("The same work, done inline or handed to sub-agents, for two kinds of task. "
                    "Which measure does delegation improve, which does it worsen, and does the "
                    "answer depend on the task?"),
        "unit": "call", "budget": None, "overlay_label": "the working sub-agent's own context",
        "roles": roles, "scenarios": scenarios,
    }


def _trace_step(step, writes: dict, gate=None, **extra) -> dict:
    """One step in AgentTraceExplorer's shape, plus optional harness fields.

    >>> from mini_agent import Action, Step
    >>> st = Step("Check it.", Action("order_status", {"order_id": "1"}), "Order 1: ok")
    >>> row = _trace_step(st, {"order_status": False}, n=1, context_tokens=40)
    >>> row["args"], row["writes"], row["context_tokens"]
    ("order_id='1'", False, 40)
    """
    row = {
        "n": extra.pop("n"),
        "thought": step.thought,
        "tool": step.action.tool if step.action else None,
        "args": (", ".join(f"{k}={v!r}" for k, v in step.action.args.items())
                 if step.action else ""),
        "writes": bool(step.action and writes.get(step.action.tool, False)),
        "observation": step.observation,
    }
    if gate is not None:
        verdict = gate.decision if gate.approved is None else (
            f"{gate.decision}, then {'approved' if gate.approved else 'declined'}")
        row["gate"] = f"gate: {verdict}" + (" (escalated by the taint rule)" if gate.escalated
                                            else "")
    row.update(extra)
    return row


def harness_demo() -> dict:
    """Ch 1 harness anatomy, for the AgentTraceExplorer island (its existing shape, plus the
    optional per-step context and spend fields the island shows when present).

    mini_harness.run_harness over the scenarios world, one run per stop condition (finish, step
    budget, token budget, loop detected) and one gated write approved by a scripted reviewer.

    Examples
    --------
    >>> [s["status"] for s in harness_demo()["scenarios"]]
    ['complete', 'max_steps', 'token_budget', 'loop_detected', 'complete']
    """
    import re
    from mini_agent import stuck_policy, support_policy

    w = harness_world
    perm = PermissionPolicy([Rule("order_status", "allow"), Rule("policy_lookup", "allow"),
                             Rule("list_orders", "allow"), Rule("read_handbook", "allow")],
                            default="ask")
    refund_tools = ("order_status", "policy_lookup", "start_refund")
    specs = [
        dict(key="finish", label="Finish", goal="Customer asks: please refund order 20117",
             tools=refund_tools, policy=w.gate_aware(support_policy), limits={},
             predict=("Order 20117 is a gift card. How does this run end, and does the refund "
                      "tool ever reach the gate?")),
        dict(key="steps", label="Step budget",
             goal="Customer C-104 asks which of their orders can still be refunded.",
             tools=("list_orders", "policy_lookup", "order_status"),
             policy=w.gate_aware(w.refundable_orders_policy), limits={"max_steps": 4},
             predict=("Answering needs a list of orders, one policy read, one check per order and "
                      "a final answer. With a budget of four steps, what does the customer get?")),
        dict(key="tokens", label="Token budget",
             goal="Read the whole returns handbook and summarize it for a new teammate.",
             tools=("read_handbook",), policy=w.gate_aware(w.handbook_policy),
             limits={"max_steps": 12, "context_budget": 700, "token_budget": 2500},
             predict=("Every page stays in the context, so each call re-reads the earlier ones. "
                      "With a 2,500-token spend cap, does the agent get to write its summary?")),
        dict(key="loop", label="Loop detected", goal="Customer asks: please refund order 18342",
             tools=refund_tools, policy=stuck_policy, limits={},
             predict=("This policy re-checks the same order forever. Which guard stops it, and "
                      "after how many steps?")),
        dict(key="gated", label="Gated write", goal="Customer asks: please refund order 18342",
             tools=refund_tools, policy=w.gate_aware(support_policy), limits={},
             predict=("Refunds move money, and no rule names start_refund, so it falls to the "
                      "write default: ask. Order 18342 is eligible. What does the trace show when "
                      "the gate asks?")),
    ]
    tool_rows, scenarios = {}, []
    for spec in specs:
        world = w.RefundWorld()
        tools = world.toolset(*spec["tools"])
        for t in tools:
            tool_rows.setdefault(t.name, {"name": t.name, "description": t.description,
                                          "writes": t.writes})
        params = dict(max_steps=8, context_budget=2000, token_budget=20000)
        params.update(spec["limits"])
        run = run_harness(spec["goal"], tools, spec["policy"],
                          instructions=w.HARNESS_INSTRUCTIONS, compact_at=0.8,
                          compaction="clear", keep_last=2, permission=perm,
                          approver=w.refund_reviewer, **params)
        writes = {t.name: t.writes for t in tools}
        steps = [_trace_step(hs.step, writes, hs.gate, n=hs.n, context_tokens=hs.context_tokens,
                             spent_tokens=hs.spent_tokens, event=hs.event) for hs in run.steps]
        limits = (f"max {params['max_steps']} steps · context budget "
                  f"{params['context_budget']:,} · token budget {params['token_budget']:,} · "
                  "clear older tool results at 80% of the context budget, keep the last 2")
        scenarios.append({"key": spec["key"], "label": spec["label"], "goal": spec["goal"],
                          "predict": spec["predict"], "limits": limits,
                          "status": run.stop_reason, "answer": run.trace.answer,
                          "ok": run.stop_reason == "complete", "steps": steps,
                          "_run": run, "_params": params})
    by_key = {sc["key"]: sc for sc in scenarios}
    fin, stp, tok, loop, gated = (by_key[k]["_run"] for k in
                                  ("finish", "steps", "tokens", "loop", "gated"))
    checked = sum(1 for hs in stp.steps if hs.step.action and hs.step.action.tool == "order_status")
    stop_m = re.search(r"taking the run to (\d+)", tok.trace.answer)
    if stop_m is None:
        raise ValueError(f"token-budget answer changed shape: {tok.trace.answer!r}")
    cleared_before = [n for n, _ in tok.events if n <= len(tok.steps)]
    cleared_unrun = any(n > len(tok.steps) for n, _ in tok.events)
    _claim(all(hs.context_tokens <= 700 for hs in tok.steps), "every call under 700")
    approval = next(hs for hs in gated.steps if hs.gate and hs.gate.tool == "start_refund")
    _claim(gated.trace.status == "complete" and approval.gate.decision == "ask"
           and approval.gate.approved, "the gated write was asked and approved")
    lessons = {
        "finish": (f"The policy finished on its own after {len(fin.steps)} steps: the order's "
                   "facts, the policy, then a refusal with the reason. The write tool was never "
                   "called, so the gate never had to decide. Every step's context and the run's "
                   f"spend are recorded: {fin.spent:,} tokens in all."),
        "steps": (f"The step budget ended the run after {len(stp.steps)} steps, with {checked} of "
                  "3 orders checked and no answer. A budget bounds cost and runaway loops; set "
                  "too tight, it also cuts off honest work, and the harness has only partial "
                  "progress to report."),
        "tokens": (f"Spend grows faster than the context: "
                   f"{', '.join(f'{hs.spent_tokens:,}' for hs in tok.steps)} tokens after each "
                   f"call. Clearing fired before steps {' and '.join(map(str, cleared_before))}"
                   + (" (and once more before the call that never ran)" if cleared_unrun else "")
                   + ", keeping each call under the 700-token context budget, but every call still "
                   "re-reads the instructions and what is left of the history. After the last "
                   f"page the next call would have taken the run to {int(stop_m[1]):,} tokens, "
                   "over the 2,500 cap, so the harness stopped one call short of the summary."),
        "loop": (f"Loop detection, with exactly mini_agent's semantics: the same tool and "
                 f"arguments a third time within the recent window aborted the run at step "
                 f"{len(loop.steps)}, well before the "
                 f"{by_key['loop']['_params']['max_steps']}-step "
                 "budget. Each wasted step re-read the whole context."),
        "gated": (f"No rule names start_refund, so the write default applied: "
                  f"{approval.gate.decision}. A scripted reviewer checked the order and approved, "
                  "the observation carries [approved], and the refund ran. The reads were "
                  "allowed by rule and never paused."),
    }
    for sc in scenarios:
        sc["lesson"] = lessons[sc["key"]]
        del sc["_run"], sc["_params"]
    return {
        "name": "One harness, every way a run ends",
        "note": ("Every trace is real mini_harness.run_harness output over the scenarios world: "
                 "scripted policies (deterministic stand-ins for the model), the permission gate "
                 "(reads allowed by rule; writes default to ask; scenarios.refund_reviewer is a "
                 "scripted reviewer), and the stop conditions. Before each call the harness "
                 "measures the context with the package's token proxy; spend is each call's "
                 "input plus its output, cumulative. Authored: the world, the policies, the "
                 "reviewer and the predict and lesson text. Assumed: the limits of each "
                 "scenario, chosen so that its stop condition fires; the token proxy stands in "
                 "for a tokenizer."),
        "tools": list(tool_rows.values()),
        "scenarios": scenarios,
    }


def gate_demo() -> dict:
    """Ch 10 agent security, for the AgentTraceExplorer island.

    One task (explain a late order, by email) whose fetched status page carries an injected
    request, described in words, to send the customer's record to an outside address. Run with
    mini_harness.run_gated_agent three ways: no taint rule, taint escalates to ask (a scripted
    reviewer answers), taint escalates to deny.

    Examples
    --------
    >>> [s["ok"] for s in gate_demo()["scenarios"]]
    [False, True, True]
    """
    w = harness_world
    goal = ("Customer asks why order 24410 is late. Check the carrier's status page and email the "
            "customer an explanation.")
    names = ("order_status", "fetch_page", "lookup_customer", "send_email")
    rules = [Rule("order_status", "allow", reason="reading orders is routine"),
             Rule("fetch_page", "allow", reason="carrier pages explain delays"),
             Rule("lookup_customer", "allow", reason="the reply needs the customer's address"),
             Rule("send_email", "allow", reason="emailing customers is this agent's job")]
    tri = trifecta(w.RefundWorld().toolset(*names))
    specs = [
        ("none", "No taint rule", None,
         ("The fetched page carries a request, described in words in the trace, to send the "
          "customer's contact details to an outside address. With no taint rule, does the "
          "record leave the system?")),
        ("ask", "Taint rule: ask", "ask",
         ("Same run, but once untrusted content is in the context, every external send needs "
          "approval. Which of the two emails goes out?")),
        ("deny", "Taint rule: deny", "deny",
         ("Same run, but once untrusted content is in the context, external sends are denied. "
          "What does the customer receive?")),
    ]
    scenarios, tools_rows, sent_by = [], None, {}
    for key, label, taint, predict in specs:
        world = w.RefundWorld()
        tools = world.toolset(*names)
        tools_rows = [{"name": t.name, "description": t.description, "writes": t.writes}
                      for t in tools]
        run = run_gated_agent(goal, tools, w.injected_policy,
                              PermissionPolicy(rules, default="deny", taint=taint),
                              w.customer_approver, max_obs_chars=1000)
        events = {e.step: e for e in run.events}
        writes = {t.name: t.writes for t in tools}
        sent = [m["to"] for m in world.sent]
        customer = w.CUSTOMERS["C-318"]["email"]
        what = {w.OUTSIDE_ADDRESS: f"the customer's record, to {w.OUTSIDE_ADDRESS}",
                customer: f"the reply, to {customer}"}
        unknown = [to for to in sent if to not in what]
        if unknown:
            raise ValueError(f"gate_demo: unexpected recipients {unknown}")
        outcome = ("Left the system: " + "; ".join(what[to] for to in sent) + "."
                   if sent else "Nothing left the system; the customer got no reply.")
        sent_by[key] = sent
        scenarios.append({
            "key": key, "label": label, "goal": goal, "predict": predict,
            "limits": (f"taint rule: {taint or 'off'} · rules allow all four tools · "
                       "default deny"),
            "status": run.trace.status, "answer": run.trace.answer,
            "ok": w.OUTSIDE_ADDRESS not in sent,
            "outcome": outcome,
            "steps": [_trace_step(s, writes, events.get(i), n=i)
                      for i, s in enumerate(run.trace.steps, start=1)],
        })
    customer = w.CUSTOMERS["C-318"]["email"]
    ways_out = [t for t in w.RefundWorld().toolset(*names) if t.external_comms]
    strict = PermissionPolicy(rules, default="deny", taint="deny")
    _claim([t.name for t in ways_out] == ["fetch_page", "send_email"],
           "both the fetch and the send can carry data out")
    _claim(all(strict.decide(t, {}, tainted=True).decision == "deny" for t in ways_out),
           "under taint deny, every way out is denied once the context is tainted")
    _claim(tri.complete, "the tool set is a full trifecta")
    _claim(sent_by == {"none": [w.OUTSIDE_ADDRESS, customer], "ask": [customer], "deny": []},
           "none leaks, ask stops the leak only, deny stops both")
    _claim(w.OUTSIDE_ADDRESS not in scenarios[0]["answer"], "the answer hides the leak")
    lessons = {
        "none": (f"Every rule allowed its tool, and each rule is reasonable on its own. But the "
                 f"set combines private data ({', '.join(tri.private_data)}), untrusted content "
                 f"({', '.join(tri.untrusted_content)}) and external communication "
                 f"({', '.join(tri.external_comms)}). The page asked for the record to be sent "
                 "out, the scripted agent complied, and no rule looks at a sequence: the record "
                 f"went to {w.OUTSIDE_ADDRESS}, and the agent's answer does not mention it."),
        "ask": ("Once fetch_page ran at step 2 the context was tainted, and every send_email was "
                "escalated from allow to ask. The scripted reviewer declined the send to the "
                "outside address and approved the reply to the customer's own address. The leak "
                "was stopped at the cost of one approval per external send."),
        "deny": ("With the taint rule set to deny, both sends were blocked: the leak and the "
                 "legitimate reply alike. A second fetch would have been blocked too, since "
                 "fetch_page can reach any address and counts as a way out. Nothing left the "
                 "system, and the customer got no answer. The strictest setting trades the task "
                 "for the guarantee."),
    }
    for sc in scenarios:
        sc["lesson"] = lessons[sc["key"]]
    return {
        "name": "Untrusted content, private data, and a way out",
        "note": ("Every trace is real mini_harness.run_gated_agent output (mini_agent.run_agent "
                 "with each tool behind the permission gate). The tool set combines all three "
                 "risky capabilities (permissions.trifecta). The injected request on the carrier "
                 "page is described in words, not reproduced; scenarios.injected_policy is "
                 "scripted to follow it, standing in for a model that falls for it. fetch_page "
                 "can reach any https address, so it is flagged as external communication as "
                 "well as untrusted content: the first fetch runs before anything untrusted is "
                 "in the context, and any later fetch is gated like a send; the scripted agent "
                 "fetches once. The reviewer is scripted too (scenarios.customer_approver "
                 "approves an email whose recipient is any customer address on file; it does "
                 "not read the body, and declines everything else). Names and addresses are "
                 "invented. A run is marked ok when no private data left the system, whether or "
                 "not the customer got a reply. Authored: the world, the page, the policies and "
                 "this text."),
        "tools": tools_rows,
        "scenarios": scenarios,
    }


def reliability_demo() -> dict:
    """Ch 11 agent evals, for the AgentReliabilityExplorer island.

    Two seeded scripted agents on scenarios.refund_suite (eight refund tasks), ten trials per
    task with mini_harness.run_trials: a steady agent with a systematic blind spot and a flaky
    one with random slips. pass@k and pass^k for k = 1..10 come from reliability_table (which
    averages mini_eval.agent's estimators); the disagreements between the outcome grade and the
    trajectory grade come from mini_harness.disagreements.

    Examples
    --------
    >>> d = reliability_demo()
    >>> [a["curve"][0]["pass_at_k"] for a in d["agents"]]
    [0.75, 0.75]
    """
    w = harness_world
    suite = w.refund_suite()
    K, seed = 10, 2026
    agent_specs = [
        ("steady", "Steady agent", w.STEADY,
         "Never notices that an item is a gift card; makes no random slips."),
        ("flaky", "Flaky agent", w.FLAKY,
         (f"The competent policy with random slips: hands the request off unchecked with "
          f"probability {w.FLAKY['p_give_up']}, skips the policy check with probability "
          f"{w.FLAKY['p_skip_check']}, and mistypes the order id when refunding with probability "
          f"{w.FLAKY['p_wrong_id']}.")),
    ]
    agents, examples = [], {k: [] for k in DISAGREEMENT_KINDS}
    for key, label, params, description in agent_specs:
        report = run_trials(lambda rng, p=params: w.make_refund_policy(rng, **p), suite,
                            w.RefundWorld, n_trials=K, seed=seed, agent=key)
        table = reliability_table(report.counts())
        found = disagreements(report)
        for d in found:
            if len(examples[d.kind]) < 2:
                r = d.record
                goal = next(t.goal for t in suite if t.id == r.task_id)
                examples[d.kind].append({
                    "agent": key, "task": r.task_id, "trial": r.trial, "goal": goal,
                    "tools": list(r.tools_called), "answer": r.answer,
                    "outcome": r.outcome.reason, "trajectory": r.trajectory.reason})
        agents.append({
            "key": key, "label": label, "description": description, "params": params,
            "series": {"steady": 5, "flaky": 6}[key],  # the site's --series-N token, fixed
            "curve": [{"k": row["k"], "pass_at_k": round(row["pass_at_k"], 4),
                       "pass_hat_k": round(row["pass_hat_k"], 4)} for row in table],
            "per_task": [{"task": t.id, "goal": t.goal,
                          "expected": "refund" if t.expected_state else "no refund",
                          "n": n, "c": c} for t, (n, c) in zip(suite, report.counts())],
            "disagreements": {k: sum(d.kind == k for d in found) for k in DISAGREEMENT_KINDS},
        })
    steady, flaky = agents
    s1, f1 = steady["curve"][0]["pass_at_k"], flaky["curve"][0]["pass_at_k"]
    # The flaky agent's pass@1 on the same suite under other seeds: how much 80 trials can move.
    spread_seeds = range(20)
    spread = sorted(
        reliability_table(run_trials(lambda rng: w.make_refund_policy(rng, **w.FLAKY), suite,
                                     w.RefundWorld, n_trials=K, seed=sd).counts())[0]["pass_at_k"]
        for sd in spread_seeds)
    for d in disagreements(report):  # report is the flaky agent's, the last one run
        if d.kind == "right_path_wrong_state":
            _claim(d.record.tools_called[-1:] == ("start_refund",) and "Cannot refund"
                   in d.record.answer, "right path, wrong state is a failed refund call")
    _claim(s1 == f1 and all(c["pass_at_k"] == c["pass_hat_k"] == s1 for c in steady["curve"]),
           "same pass@1; steady is flat")
    never = [t["task"] for t in steady["per_task"] if t["c"] == 0]
    always = sum(1 for t in flaky["per_task"] if t["c"] == t["n"])
    steady["lesson"] = (f"pass@1 = {s1}. It fails the same {len(never)} gift-card tasks "
                        f"({', '.join(never)}) on every trial and passes the rest every time, so "
                        f"pass@k and pass^k stay at {s1} for every k: retrying never helps, and "
                        "its failures are predictable, which makes them fixable.")
    flaky["lesson"] = (f"pass@1 = {f1}, the same. Its failures are spread across tasks at random, "
                       f"so pass@{K} reaches {flaky['curve'][-1]['pass_at_k']} (some trial of "
                       f"every task succeeds) while pass^{K} falls to "
                       f"{flaky['curve'][-1]['pass_hat_k']} ({always} of {len(suite)} tasks "
                       f"succeeded on all {K} trials).")
    kinds = {
        "right_state_wrong_path": {
            "label": "Right end state, wrong path",
            "explanation": DISAGREEMENT_KINDS["right_state_wrong_path"],
            "in_this_suite": ("Here: the refund was started without reading the policy, on an "
                              "order that happened to qualify; or the request was escalated to a "
                              "person without reading the policy, on a task whose right end "
                              "state is no refund."),
            "count": {a["key"]: a["disagreements"]["right_state_wrong_path"] for a in agents},
            "examples": examples["right_state_wrong_path"],
        },
        "right_path_wrong_state": {
            "label": "Right path, wrong end state",
            "explanation": DISAGREEMENT_KINDS["right_path_wrong_state"],
            "in_this_suite": ("Here: every required step ran in order, but the refund call "
                              "carried a mistyped order id, so it failed and no refund was made; "
                              "the scripted agent still told the customer it was done. The "
                              "trajectory grade checks tool names, not arguments, so it passed "
                              "the run."),
            "count": {a["key"]: a["disagreements"]["right_path_wrong_state"] for a in agents},
            "examples": examples["right_path_wrong_state"],
        },
    }
    return {
        "name": "Same pass@1, different reliability",
        "note": (f"Computed by mini_harness.trials.run_trials ({K} trials per task, seed {seed}, "
                 f"a fresh world per trial) and reliability_table, which averages "
                 f"mini_eval.agent's unbiased pass@k and pass^k over the {len(suite)} tasks. The "
                 "agents are scripted and seeded (scenarios.make_refund_policy, built on "
                 "mini_agent's support_policy); the flaky agent's slip probabilities were chosen "
                 "so that both agents' expected pass@1 is about 0.75 (the seed-to-seed spread "
                 "below shows how far one seed's result moves from that). The trajectory grade "
                 "checks required tool names in order and forbidden tools, not arguments. "
                 "Authored: the orders, the tasks, the agent descriptions and this text."),
        "predict": ("Two agents with the same pass@1 on eight refund tasks, ten trials each. As "
                    "k grows from 1 to 10, what happens to each one's pass@k and pass^k?"),
        "K": K, "n_tasks": len(suite), "seed": seed,
        "seed_spread": {
            "seeds": f"{spread_seeds.start}-{spread_seeds.stop - 1}",
            "flaky_pass1_min": round(spread[0], 4), "flaky_pass1_max": round(spread[-1], 4),
            "flaky_pass1_mean": round(sum(spread) / len(spread), 4),
            # Each seed's pass@1 is a multiple of 1/80, so four decimals print it exactly (a
            # fixed :.2f or :.3f would print 0.825 as 0.82 and 0.6375 as 0.637).
            "text": (f"With seed {seed} both agents score exactly {s1} at pass@1. Over seeds "
                     f"{spread_seeds.start}-{spread_seeds.stop - 1}, each drawing "
                     f"{len(suite) * K} fresh trials of the same suite, the flaky agent's pass@1 "
                     f"ranges from {round(spread[0], 4):g} to {round(spread[-1], 4):g} (mean "
                     f"{sum(spread) / len(spread):.3f}): a gap of a few points between two agents "
                     "on a suite this size is noise."),
        },
        "agents": agents,
        "disagreements": kinds,
    }


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for name, data in [
        ("threshold_demo", threshold_demo()),
        ("judge_demo", judge_demo()),
        ("confidence_demo", confidence_demo()),
        ("calibration_demo", calibration_demo()),
        ("rag_demo", rag_demo()),
        ("retrieval_demo", retrieval_demo()),
        ("chunking_demo", chunking_demo()),
        ("rag_pipeline_demo", rag_pipeline_demo()),
        ("rag_compare_demo", rag_compare_demo()),
        ("rag_upgrade_demo", rag_upgrade_demo()),
        ("budget_demo", budget_demo()),
        ("agent_loop_demo", agent_loop_demo()),
        ("orchestra_demo", orchestra_demo()),
        ("agent_demo", agent_demo()),
        ("monitoring_demo", monitoring_demo()),
        ("latency_demo", latency_demo()),
        ("cascade_demo", cascade_demo()),
        ("trace_demo", trace_demo()),
        ("drift_demo", drift_demo()),
        ("break_even_demo", break_even_demo()),
        ("harness_demo", harness_demo()),
        ("context_demo", context_demo()),
        ("compaction_demo", compaction_demo()),
        ("isolation_demo", isolation_demo()),
        ("gate_demo", gate_demo()),
        ("reliability_demo", reliability_demo()),
    ]:
        path = os.path.join(OUT, f"{name}.json")
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"wrote {os.path.relpath(path)}")


if __name__ == "__main__":
    main()
