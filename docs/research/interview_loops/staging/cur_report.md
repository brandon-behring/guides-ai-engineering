# Researcher `cur` report: laws behind the currency review of Chapter 6 (2026-12-07)

Scope: the ten items the integrator listed after the currency review
(`review_2026-12-07/reviews/currency.md`, Chapter 6 findings). Every page below was cached on
2026-12-07 with `cache_source.py` into `staging/cur_cache_manifest.yml`; every excerpt was printed by
`find_excerpt.py` and re-checked as a literal substring of the cached text. The reviewer's quotes were
used only as leads. All claims have `chapters: []`.

## 1. Claims staged (25)

Tier: `policy/official` for statutes, regulations and Commission or agency pages; `other/primary`
for the court filing; `vendor/primary` for the vendor page.

| id | claim, in a few words | source (URL), date | scope |
|---|---|---|---|
| `claim_cur_eu_guidelines_workplace_candidates` | Commission guidelines: "workplace" in Art. 5(1)(f) covers candidates in selection and hiring; emotion recognition in recruitment is a prohibited example; the guidelines are non-binding, the CJEU gives the authoritative interpretation | `https://ec.europa.eu/newsroom/dae/redirection/document/112367` (C(2025) 5052 final, 29.7.2025, para. (5) and (254)); library page `https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-prohibited-artificial-intelligence-ai-practices-defined-ai-act` | EU; the Commission's own reading, which it says is non-binding |
| `claim_cur_eu_art50_interaction_notice` | Art. 50(1): providers must design AI systems that interact with people so those people are told they are dealing with an AI system, unless that is obvious; 50(5): at the latest at the first interaction | `https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50` (accessed; consolidated text as at 2026-07-27) | EU; a duty on **providers** |
| `claim_cur_eu_art50_application_date` | Art. 113: applies from 2026-08-02, and none of the exceptions in (a) to (d) names Chapter IV. Art. 111 names Art. 50 only in paragraph 4, a transition to 2026-12-02 for **50(2)** | `.../article-113`, `.../article-111`, `.../article-50` | EU; see the 111(2) warning below |
| `claim_cur_eu_art111_2_legacy_high_risk` | Art. 111(2) as amended: high-risk systems on the market before the Chapter III date are covered only after significant design changes; public-authority systems must comply by 2030-08-02 | `.../article-111`, `.../article-113` | EU; operators of high-risk systems |
| `claim_cur_eu_art113a_chapter2_exceptions` | Art. 113(a) as amended: Chapters I and II apply from 2025-02-02, except Art. 5(1) points (ba), (bb) and 5(1a), (1b), which apply from 2026-12-02. Point (f) is not an exception | `.../article-113` | EU |
| `claim_cur_gdpr_art22_automated_decisions` | GDPR Art. 22(1), the three exceptions in (2), and the human-intervention minimum in (3) for the contract and explicit-consent cases; applies from 2018-05-25 (Art. 99(2)) | `https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679` (the text as published, not a consolidated version) | EU; data subjects; a duty on **controllers**; decisions "based solely on automated processing" only |
| `claim_cur_gdpr_recital71_erecruiting` | Recital 71 gives "e-recruiting practices without any human intervention" as an example, and lists the safeguards, including an explanation | same EUR-Lex page | EU; a recital, not an article |
| `claim_cur_colorado_sb26_189_scope` | SB 26-189 (signed 2026-05-14) repeals and reenacts the SB 24-205 part. "Consumer" includes a job applicant who is a Colorado resident; employment is a covered domain; covered ADMT; deployer | signed act `https://leg.colorado.gov/bill_files/116489/download`; bill page `https://leg.colorado.gov/bills/SB26-189` | Colorado; deployers doing business in Colorado |
| `claim_cur_colorado_sb26_189_materially_influence` | "Materially influence" means a non-de minimis factor that affects the outcome. Summarize-only tools that produce no score or inference are not consequential decisions | signed act | Colorado |
| `claim_cur_colorado_sb26_189_notice` | 6-1-1704(1): a clear and conspicuous notice **before** a covered ADMT materially influences a consequential decision; (2): a public notice at points of interaction complies | signed act | Colorado; a duty on **deployers** |
| `claim_cur_colorado_sb26_189_adverse_outcome_explanation` | 6-1-1704(3): after an adverse outcome, within thirty days of the decision, a plain-language description of the decision and the ADMT's role | signed act | Colorado; deployers |
| `claim_cur_colorado_sb26_189_human_review` | 6-1-1705(1)(a)(II): on the consumer's request after an adverse outcome, meaningful human review and reconsideration, "to the extent commercially reasonable" | signed act | Colorado; deployers |
| `claim_cur_colorado_sb26_189_effective_date` | Section 5: takes effect 2027-01-01, apart from the provisions in its (2), which take effect on passage; applies to decisions made on or after 2027-01-01 | signed act | Colorado; from a future date |
| `claim_cur_colorado_xai_weiser_stipulation` | Joint motion and stipulation (Doc. 22, filed 2026-04-24, D. Colo. 1:26-cv-01515): the AG agrees not to begin enforcement of SB24-205 or replacing legislation until 14 days after the court rules on xAI's forthcoming preliminary-injunction motion; xAI will file that motion within 28 days after final adoption of the implementing rules | `https://storage.courtlistener.com/recap/gov.uscourts.cod.253513/gov.uscourts.cod.253513.22.0.pdf` | the parties' stipulation only; no court order cached |
| `claim_cur_cppa_admt_compliance_date` | CPPA regulations effective 2026-01-01 (OAL approval 2025-09-22). §7200: a business already using ADMT for significant decisions must comply by 2027-01-01 | `https://cppa.ca.gov/regulations/ccpa_updates.html`; `https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf` | California; **businesses**; from a future date |
| `claim_cur_cppa_admt_hiring_significant_decision` | §7001(ddd): a significant decision includes employment opportunities, defined to include hiring | approved text | California |
| `claim_cur_cppa_admt_definition_human_involvement` | §7001(e): ADMT replaces or substantially replaces human decisionmaking; human involvement requires all three of (A) to (C) | approved text | California |
| `claim_cur_cppa_admt_preuse_notice` | §7220: a Pre-use Notice at or before collection of the personal information. It names the opt-out, or the appeal when the business relies on the (b)(1) exception, or the specific exception relied on | approved text | California; businesses |
| `claim_cur_cppa_admt_opt_out_and_exceptions` | §7221(a): opt-out. (b)(1): a human-appeal alternative. (b)(2): the hiring exception, where the ADMT is used solely to assess ability to perform at work and works without unlawful discrimination | approved text | California; businesses |
| `claim_cur_cppa_admt_consolidated_notice_example` | §7220(e)(2): example of one notice to a job applicant covering resume-screening software and software that evaluates "vocal intonation, facial expression, and gestures" | approved text | California; an example of a consolidated notice |
| `claim_cur_ccpa_consumer_definition` | Civ. Code §1798.140(i): a "consumer" is a natural person who is a California resident; the regulations adopt the §1798.140 definitions | `https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf` (the CPPA's posted copy of the statute, "effective 01/01/2026"; leginfo refused, see §3) | California residents |
| `claim_cur_ccpa_applicant_exemption_inoperative` | §1798.145(m): the exemption for job-applicant and employee information "shall become inoperative on January 1, 2023" | same CPPA statute copy | California. **Beyond the list**: staged because it decides whether applicants are covered; drop it if unwanted |
| `claim_cur_maryland_facial_recognition_interview` | Lab. & Empl. §3-717: no facial recognition service may create a facial template during an applicant's interview without a signed waiver, which must state four things | `https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gle&section=3-717&enactments=false` (accessed; the page gives no effective date) | Maryland; **employers**; applicants; interviews |
| `claim_cur_illinois_idhr_rules_page` | The IDHR rules page lists Title 56 Part 2520 Subparts A to H and other Parts. None names AI or automated decisions | `https://dhr.illinois.gov/about-us/rules-and-regulations.html` (accessed) | Illinois; only what the page lists |
| `claim_cur_hirevue_opt_out_paths` | Hirevue's product page lists "AI opt out paths", "Candidates can opt out", "Equivalent AI and non-AI paths", and "Recruiters always make the final call" | `https://www.hirevue.com/solutions/ai-interviewer` (metadata: published 2026-09-02, modified 2026-09-10) | the vendor's own claims about a product; whether an employer turns these on is not stated |

## 2. Per item: what the evidence supports, and what it does not

1. **Commission guidelines.** Supported: para. (254), the recruitment example, and non-binding status,
   which the document states itself (para. (5)) and the library page repeats. Not supported:
   - "p. 80". In the extracted text, para. (254) sits on printed page 81; the footer "80" comes
     before para. (253).
   - Any claim that a court has adopted this reading.
2. **Article 50.** Supported: the 50(1) duty on providers, the "obvious" exception, and the 50(5)
   timing. Article 113's general date is 2026-08-02, and none of its exceptions names Chapter IV.
   Article 111 names 50(2) only, in paragraph 4. Not supported: that 50(1) reaches **every** AI
   interviewer on the market. See the 111(2) warning in §4.
3. **Articles 111(2) and 113(a).** Both are supported as amended. Point (f) is not among 113(a)'s
   exceptions.
4. **GDPR.** Supported: Art. 22(1), (2) and (3), Recital 71, and the 2018-05-25 application date.
   Not researched, per the brief: the pending Digital Omnibus amendment to Art. 22. If a chapter
   mentions it, someone must first cache the Council and Parliament pages.
5. **Colorado SB 26-189.** Everything asked is supported from the signed act and the bill page.
   - The act text is a scan. Its extracted text has artifacts, for example "EMPLOYMENT ORAN
     EMPLOYMENTOPPORTUNITYTHATCREATES" and "ADMTTO". The excerpts keep them verbatim.
   - Not supported: the AG's rule adoption. Its page did not cache (§3).
6. **Enforcement position.** Supported: what the parties stipulated in Doc. 22 and when they filed it.
   Not supported:
   - What the court ordered. The reviewer's "2026-04-27" comes from press reports; the order was not
     opened.
   - Whether the trigger has run. The xAI motion is due 28 days after "final adoption of rulemaking",
     and the adoption date is on the AG page, which did not cache.
7. **California.** Supported: every listed provision, and the CCPA "consumer" definition. That
   definition comes from the CPPA's posted copy of the statute, not from leginfo (§3).
   - Cross-check: each ADMT excerpt also appears in the CPPA's consolidated regulations effective
     1/1/2026. That file was cached but is not in the manifest (§3). So the excerpts are adopted text,
     not struck text from the approved-text PDF, whose underline and strikethrough the extraction
     loses.
   - Not supported: the CCPA's definition of "business", the thresholds that decide which employers
     are covered. It is not quoted and was not researched.
8. **Maryland.** Supported: (b), (c)(1), the waiver's four contents, and the definitions. Not
   supported: an effective or enactment date, which the page does not print.
9. **Illinois.** Not supported: the 775 ILCS 5/2-101 definition of "employee", because the page
   failed to cache (§3). Supported: what the IDHR rules page lists.
10. **HireVue.** Supported, as the vendor's claims. It overlaps the existing
    `claim_plat_hirevue_ai_interviewer`, which quotes the "AI opt-out" and "non-AI pathways" lines.
    Mine adds "Candidates can opt out", "Equivalent AI and non-AI paths", "Recruiters always make the
    final call" and the page dates. The page spells the name "Hirevue".

## 3. Pages that failed, and workarounds used

- **775 ILCS 5/2-101** (`https://www.ilga.gov/Documents/legislation/ilcs/documents/077500050K2-101.htm`)
  could not be cached: `<urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed:
  unable to get local issuer certificate>`. The server sends the leaf certificate without its Sectigo
  intermediate (`openssl s_client`: "Verify return code: 21"). Five retries failed the same way, and
  no other cache holds the page. **No claim.** Certificate verification was not bypassed.
- **Colorado AG** (`https://coag.gov/ai/`): HTTP 202 with an empty body and `x-amzn-waf-action:
  challenge`, an AWS WAF bot challenge to the toolkit's User-Agent. **No claim.** The empty capture
  was left out of the manifest. The reviewer's "On November 19, 2026, the Department adopted the ADMT &
  Chatbot Safety Act Rules" is therefore uncached.
- **leginfo, Civ. Code §1798.140**: HTTP 403 for three URL forms, with both the toolkit's and curl's
  User-Agent. Instead, the CPPA's own posted copy of the statute was cached and quoted
  (`https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf`, headed "CALIFORNIA CONSUMER PRIVACY ACT OF
  2018 effective 01/01/2026 – AB 137, AB 566 update posted to cppa.ca.gov December 2025"). If only
  leginfo will do, drop the two `claim_cur_ccpa_*` claims.
- **EC guidelines PDF**: the server sends `Content-Type: /`, so `cache_source.py` stored the bytes
  `raw_only`. The bytes are a PDF (`%PDF-1.7`). Its text was extracted from the cached blob with
  `research_toolkit/scripts/reextract_pdfs.py` (the same pdfplumber cascade), run on a scratch copy of
  the entry. The staging-manifest entry says so in `extraction_warnings`, and keeps `content_type`
  as the server sent it.
- **Misnamed file, not used**: `https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf`
  holds the CCPA **regulations** (Title 11), effective 1/1/2026, not the statute. It was cached and
  used only for the cross-check in §2.7, and it is not in the manifest.

## 4. Where the reviewer's quotes go beyond the cached page, and scope warnings

**Where the reviewer's quotes go beyond the cached page**

- **Article 111.** "Its new paragraph 4 gives a transition for Article 50(2) only" is true of
  paragraph 4. But paragraph 2 says "**this Regulation** shall apply to operators of high-risk AI
  systems" already on the market before the Chapter III date (2027-12-02 for Annex III) "only if ...
  those systems are subject to significant changes in their designs". It is not limited to Chapter III.
  - The text alone does not settle whether Article 50(1) reaches a high-risk AI interviewer placed on
    the market before 2027-12-02 and not significantly changed.
  - A writer may say "Article 50 applies from 2026-08-02". The writer must not say it covers every AI
    interviewer already in use without noting 111(2).
- **GDPR Art. 22(3).** The quote leaves out its own scope: "In the cases referred to in points (a)
  and (c) of paragraph 2", meaning contract necessity and explicit consent. For decisions authorised
  by law (point (b)), the safeguards are whatever that law lays down. And Art. 22(1) covers only
  decisions "based solely on automated processing" with legal or similarly significant effects.
- **CPPA §7001(e).** The gloss "a tool whose output a qualified person reviews falls outside it" is
  looser than the text. Human involvement requires all three: the reviewer (A) knows how to interpret
  and use the output, (B) reviews and analyzes it and other relevant information, and (C) has
  authority to make or change the decision.
- **CPPA §7220(e)(2)** is an example of a consolidated notice. It is not a statement that
  vocal-intonation software is ADMT in every deployment.
- **Colorado covered domain.** The full item is "employment or an employment opportunity **that
  creates or may create an employer-employee relationship**". The reviewer's "EMPLOYMENT OR AN
  EMPLOYMENT OPPORTUNITY" stops short of that limit.
- **Colorado dates.** The bill page's session-law row lists "Effective Date 05/14/2026", the signing
  date. The act's own Section 5 governs: effective 2027-01-01, apart from the listed on-passage
  provisions.
- **Illinois.** "Lists only Subparts A–H of Part 2520" is narrower than the page, which lists many
  Parts (2500, 2510, 2520, 2525 ... 5220). What holds is that none names AI. The law-firm reports of
  rules proposed in May 2026 and withdrawn on 2026-06-02 were not opened and stay leads.
- **Guidelines date.** The library page says "Publication 04 February 2025" and also lists an
  "Approval of the content of the draft Communication". The cached document is C(2025) 5052 final,
  29.7.2025. Date the guidelines by the document, "July 2025", as the reviewer did, and do not mix the
  two dates.

**Scope warnings a writer must keep**

- **Providers vs deployers or employers.**
  - AI Act 50(1) binds **providers** (the vendor).
  - GDPR Art. 22 binds **controllers**.
  - Colorado binds **deployers** doing business in Colorado, and separately developers.
  - The CPPA rules bind **businesses** under the CCPA. The definition of business was not quoted.
  - Maryland binds **employers**.
- **Who is protected.**
  - Colorado: employees, **job applicants who are Colorado residents**, and any individual whose
    opportunity in Colorado is evaluated by a person doing business there.
  - California: consumers, meaning **California residents**. The employee and applicant exemption has
    been inoperative since 2023-01-01.
  - Maryland: **applicants** in an employment interview.
  - GDPR: data subjects.
  - AI Act 50(1): natural persons interacting with the system.
- **From when.**
  - AI Act 5(1)(f): since 2025-02-02.
  - AI Act 50: from 2026-08-02 (the general date), subject to the 111(2) question above.
  - GDPR: since 2018-05-25.
  - Colorado: from **2027-01-01**, for decisions made on or after that date.
  - California ADMT: compliance by **2027-01-01** for existing uses.
  - Maryland: no date on the page.
- **Rights that are conditional.**
  - Colorado human review is on **request**, after an **adverse outcome**, "to the extent
    commercially reasonable".
  - The California opt-out has a human-appeal alternative and a hiring exception.
  - GDPR 22(3) applies only in the contract and explicit-consent cases.
- **Tools that fall outside.**
  - Colorado excludes tools that only summarize, organize or present information for human review
    without a score, ranking or inference, and incidental uses.
  - California covers only technology that replaces or substantially replaces human decisionmaking.
- **Colorado enforcement.** The stay is a **stipulation by the parties** in one case, filed
  2026-04-24. It was filed before SB 26-189 and refers to "legislation replacing or amending SB24-205
  enacted during this legislative session". It does not name SB 26-189. That SB 26-189 replaces SB
  24-205's provisions comes from the bill page's own summary. The stipulation's end date is tied to a
  ruling on a motion that, on the cached evidence, has not been filed.
- **The guidelines.** They are the Commission's non-binding reading. Only the CJEU interprets
  authoritatively.
- **Existing ledger claims this updates.** None is false, but two are now incomplete:
  - `claim_plat_eu_emotion_recognition_ban` says "Whether a given recruitment use falls under
    'workplace' is not settled by this text". Pair it with
    `claim_cur_eu_guidelines_workplace_candidates`.
  - `claim_plat_eu_high_risk_dates` says Chapters I and II have applied since 2025-02-02. Since the
    Omnibus, some Article 5 points apply from 2026-12-02 (`claim_cur_eu_art113a_chapter2_exceptions`).
- **Seen on a cached page but not staged:** Art. 50(3) puts a duty on **deployers** of emotion
  recognition systems to inform exposed persons. It was not in the list.

## 5. Dated names for `scripts/freshness/dated_names.tsv`

- **Company and product:** Hirevue / HireVue (company), "AI Interviewer" (product); xAI (already
  listed).
- **Laws and regulators** (kind `law`; the existing `hiring-law` row covers "AI Act" and "Digital
  Omnibus"): GDPR; "SB 26-189" / "SB26-189"; "SB 24-205" / "SB24-205"; "Automated Decision-Making
  Technology Act" (the reviewer's name for SB 26-189; the act itself is titled "Automated
  Decision-Making Technology in Consequential Decisions"); CCPA / "California Consumer Privacy Act";
  CPPA / "California Privacy Protection Agency"; "ADMT" (if used as a regulatory term);
  "§3-717" / "facial recognition service" (Maryland). Run both lints over the whole repository before
  adding rows: "GDPR" and "CCPA" may already appear in other guides.

## 6. `build_ledger.py --check`, verbatim (last lines)

```
$ python3 scripts/research/build_ledger.py docs/research/interview_loops \
    --check docs/research/interview_loops/staging/cur_claims.yml \
    --extra-manifest docs/research/interview_loops/staging/cur_cache_manifest.yml --content-root src/content
check: 25 claims, 136 evidence entries, 143 anchored links in cur_claims.yml
```

Exit status 0. The check prints only that one line on success.

Also run: `python3 scripts/freshness/known_false.py` reported "0 match(es) of 64 phrases", and the
`known_false.tsv` patterns match nothing in `cur_claims.yml`.
