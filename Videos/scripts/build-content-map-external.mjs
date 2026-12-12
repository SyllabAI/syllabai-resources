#!/usr/bin/env node
/**
 * build-content-map-external.mjs — T-VIDEOMAP-P2B/P2C/P2D Step 5: emit the
 * OWNER-REVIEWED external-lane drafts into the hub clone as data files.
 *
 * Inputs : Videos/drafts/<course>/video-map.draft.external.json (reviewState
 *          owner-reviewed-external — run apply_self_review.py first) +
 *          owner-review-verdicts.json + the hub clone's spines.
 * Output : <hub>/apps/hub/content/video-map/<course>.json (schema
 *          hub.video-map/1 — ONLY reviewed:true rows) + registry.json update
 *          + flags.json videoMap.courses update.
 *
 * Merge mode: igcse-biology-19 already ships a site-lane map (P2, hub PR
 * #574). Its file is UPDATED: external videos appended (existing site video
 * entries win), approved external mappings appended, review block gains a
 * `lanes` array (site lane untouched, external lane recorded), coverage
 * recomputed over the UNION.
 *
 * Gates (plan §8, adapted): review law (zero reviewed:false in output),
 * referential integrity (every spec code in the spine; ids ^[\w-]{11}$; no
 * duplicate video ids; every mapping.video in videos[]; every external video
 * entry carries provider+watchUrl), coverage census recomputed from the
 * emitted mappings and asserted against the draft — never hand-written.
 *
 * Usage: node build-content-map-external.mjs <hubCloneRoot>
 */

import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import { execSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const VIDEOS = resolve(__dirname, "..");
const HUB = resolve(process.argv[2] || ".");
const MAPDIR = join(HUB, "apps/hub/content/video-map");
const SPINES = join(HUB, "apps/hub/spines");
const CONTENT = join(HUB, "apps/hub/content");

const sha256 = (p) => createHash("sha256").update(readFileSync(p)).digest("hex");
const REJECTS_OF = (v, task) => (v.rejects || []).map((r) => ({ ...r, lane: task }));

/**
 * Mirror-drift gate: apps/hub/spines/<course>.json is the emit-time
 * validation reference, apps/hub/content/<course>/curriculum.json is the
 * RENDER plane of record. When the two drift, rows pass every gate here and
 * still join nothing at render time — the exact igcse-chemistry-19 failure
 * (87 rows validated against the stale bare-code mirror while the render
 * spine carried the canonical 4CH1- register: join 0, badge 119/182, every
 * lesson row invisible since the P4 pass). Spec codes were re-issued
 * canonically by the subject-identity lanes; the mirrors must follow. This
 * gate makes any future re-issue a build-time break instead of a silent
 * render void. (igcse-geography-19 drifted the same way; it has no video
 * rows yet, so only the mirror itself was repaired.)
 */
function assertSpineMirror(course, spine) {
  const cf = join(CONTENT, course, "curriculum.json");
  if (!existsSync(cf)) return; // no content-plane curriculum — other gates own that
  const cs = new Set(
    JSON.parse(readFileSync(cf, "utf8")).nodes
      .filter((n) => n.family === "SPEC_POINT").map((n) => n.code)
  );
  const ss = new Set(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => n.code)
  );
  const offenders = [...ss].filter((c) => !cs.has(c));
  if (offenders.length || cs.size !== ss.size)
    errors.push(
      `${course}: SPINE MIRROR DRIFT — apps/hub/spines/${course}.json SPEC_POINT codes differ from ` +
      `apps/hub/content/${course}/curriculum.json (the render plane of record); first offenders: ` +
      `${offenders.slice(0, 3).join(", ")}. Re-sync the spines/ mirror before emitting — rows would ` +
      `pass emit validation and join nothing at render time.`
    );
}

const FRESH = [
  "igcse-chemistry-19", "igcse-physics-19", "igcse-maths-a-18-higher",
  "cie-igcse-biology-23", "cie-igcse-chemistry-23", "cie-igcse-physics-23",
  "cie-a-level-biology-25", "cie-a-level-chemistry-25", "cie-a-level-physics-25",
];
const MERGE = ["igcse-biology-19"];
// P2E: a SECOND external lane (PhysicsOnline) for the three physics courses —
// draft + verdicts live in video-map.draft.external-p2e.json / owner-review-verdicts.p2e.json
const P2E = ["cie-a-level-physics-25", "cie-igcse-physics-23", "igcse-physics-19"];
// P4 scale pass: 8 NEW direct-match external lanes (4 shelf-direct Cognito maths
// + 4 mechanics cross-subject) run the standard fresh path below. The 35 inherit
// courses are NOT drafted per-course: they are derived at build time from the
// committed containment map (drafts/_p4/inheritance-map.json) applied to the
// owner-approved parent rows — no new LLM mapping decisions, derivation itself
// spot-checked (drafts/_p4/owner-review-verdicts.p4-inherit.json).
const P4_FRESH = [
  "cie-igcse-maths-25-extended", "cie-igcse-further-maths-additional-maths-25",
  "igcse-maths-b-16", "igcse-further-maths-19",
  "cie-a-level-maths-20-mechanics", "cie-as-maths-20-mechanics",
  "ial-maths-20-mechanics-1", "ial-maths-20-mechanics-2",
];

const errors = [];
const registryPath = join(MAPDIR, "registry.json");
const registry = existsSync(registryPath)
  ? JSON.parse(readFileSync(registryPath, "utf8"))
  : { schema: "syllabai-hub.video-map-registry/1", generatedUtc: "", courses: {} };

for (const course of [...FRESH, ...MERGE, ...P4_FRESH]) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external.json"), "utf8"));
  // igcse-biology-19 keeps its P2 site-lane owner-review-verdicts.json untouched;
  // the external-lane verdicts live in owner-review-verdicts.external.json there.
  const vname = MERGE.includes(course) ? "owner-review-verdicts.external.json" : "owner-review-verdicts.json";
  const verdicts = JSON.parse(readFileSync(join(D, vname), "utf8"));
  let p2eDraft = null, p2eVerdicts = null;
  if (P2E.includes(course)) {
    p2eDraft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p2e.json"), "utf8"));
    p2eVerdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p2e.json"), "utf8"));
  }
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);

  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: reviewState is "${draft.reviewState}" — apply review first`);
  if (p2eDraft && p2eDraft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p2e reviewState is "${p2eDraft.reviewState}" — apply review first`);

  let rows = draft.mappings; // extended with site rows (merge mode) and p2e rows below

  // ------------------------------------------------ videos assembly
  let videos, siteMeta = null;
  if (MERGE.includes(course)) {
    // read the PRISTINE site-lane map from origin/main — never this branch's own
    // output (idempotency: the worktree file may already carry merged rows and
    // a merged review block, which would corrupt the lanes/counts)
    const pristine = execSync(
      `git -C "${HUB}" show origin/main:apps/hub/content/video-map/${course}.json`,
      { maxBuffer: 64 * 1024 * 1024 });
    const hubFile = JSON.parse(pristine);
    siteMeta = hubFile;
    const siteIds = new Set(hubFile.videos.map((v) => v.id));
    const ext = draft.videos.filter((v) => !siteIds.has(v.id));
    videos = [...hubFile.videos, ...ext];
    for (const v of ext)
      if (!v.provider || !v.watchUrl) errors.push(`${course}: external video ${v.id} missing provider/watchUrl`);
    // union: site mappings (already owner-reviewed at P2) + approved external rows.
    // Idempotency: if the worktree hub file already carries external rows from a
    // previous emit, drop them here — the draft is the only source for that lane.
    const siteRows = hubFile.mappings.filter((m) => m.method !== "llm-draft-external");
    rows = [...siteRows, ...draft.mappings];
  } else {
    videos = draft.videos;
    for (const v of videos)
      if (!v.provider || !v.watchUrl) errors.push(`${course}: external video ${v.id} missing provider/watchUrl`);
  }
  if (p2eDraft) {
    // second external lane: union videos by id (primary lane's entry wins), append its rows
    const have = new Set(videos.map((v) => v.id));
    for (const v of p2eDraft.videos) {
      if (!have.has(v.id)) { videos.push(v); have.add(v.id); }
      if (!v.provider || !v.watchUrl) errors.push(`${course}: p2e video ${v.id} missing provider/watchUrl`);
    }
    rows = [...rows, ...p2eDraft.mappings];
  }

  // ------------------------------------------------ review-law + integrity gates
  // method gate: site rows carry no method; external lanes carry
  // llm-draft-external; the P9+ committed anchor law adds paper-code rows and
  // the P4 inherit lane adds inherited-external rows to shipped MERGE-course
  // files — the pristine-read keeps them and the P15/P16-era wipe-and-re-add
  // sections own their ids, so the gate must tolerate all three (the P15
  // Belal-Sir anchors on this MERGE course tripped the pre-P9 gate in the
  // P16 replay; disclosed builder fix, 2026-11-20).
  for (const m of rows) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed row leaking into content (${m.video})`);
    if (m.method !== undefined && m.method !== "llm-draft-external"
        && m.method !== "paper-code" && m.method !== "inherited-external")
      errors.push(`${course}: row has unexpected method (${m.video})`);
  }
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: external row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: external row must carry boardMismatch:true (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad video id ${m.video}`);
    for (const code of m.specs)
      if (!specByCode.has(code)) errors.push(`${course}: spec ${code} not in spine (${m.video})`);
  }
  if (p2eDraft) {
    for (const m of p2eDraft.mappings) {
      if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
        errors.push(`${course}: unreviewed p2e row leaking into content (${m.video})`);
      if (m.method !== "llm-draft-external")
        errors.push(`${course}: p2e row missing method (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p2e row must carry boardMismatch:true (${m.video})`);
      if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p2e video id ${m.video}`);
      for (const code of m.specs)
        if (!specByCode.has(code)) errors.push(`${course}: p2e spec ${code} not in spine (${m.video})`);
    }
  }
  if (errors.length) break;

  if (new Set(videos.map((v) => v.id)).size !== videos.length)
    errors.push(`${course}: duplicate video ids after assembly`);
  // no duplicate (video, specs) rows across the union
  const seenPairs = new Set();
  for (const m of rows) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (seenPairs.has(k)) errors.push(`${course}: duplicate mapping row ${k}`);
    seenPairs.add(k);
  }
  const videoIds = new Set(videos.map((v) => v.id));
  for (const m of rows)
    if (!videoIds.has(m.video)) errors.push(`${course}: mapping references unknown video ${m.video}`);
  if (errors.length) break;

  // ------------------------------------------------ census (recomputed, asserted)
  const allSpecs = new Set(rows.flatMap((m) => m.specs));
  const mappedVideos = new Set(rows.map((m) => m.video));
  const coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecs.size,
    specPointsUnmapped: specByCode.size - allSpecs.size,
    videosTotal: videos.length,
    videosMapped: mappedVideos.size,
    videosUnmapped: videos.length - mappedVideos.size,
    mappingRows: rows.length,
    byConfidence: {
      high: rows.filter((m) => m.confidence === "high").length,
      medium: rows.filter((m) => m.confidence === "medium").length,
      low: rows.filter((m) => m.confidence === "low").length,
    },
  };
  const dc = draft.coverage;
  {
    // primary-lane census check (both modes: draft.mappings is the external-only primary lane)
    const extRows = draft.mappings;
    const extSpecs = new Set(extRows.flatMap((m) => m.specs));
    if (extSpecs.size !== dc.specPointsDraftedHere || extRows.length !== dc.rows)
      throw new Error(`${course}: census mismatch between draft.coverage and recomputed external rows`);
    if (p2eDraft) {
      const p2eSpecs = new Set(p2eDraft.mappings.flatMap((m) => m.specs));
      if (p2eSpecs.size !== p2eDraft.coverage.specPointsDraftedHere || p2eDraft.mappings.length !== p2eDraft.coverage.rows)
        throw new Error(`${course}: census mismatch between p2e draft.coverage and recomputed rows`);
    }
  }

  // ------------------------------------------------ review provenance
  let review;
  if (siteMeta) {
    // Post-merge re-runs read the MERGED file from origin/main: the site lane then
    // lives in review.lanes[0] and the top-level rows/rejects are the previous
    // UNION — using them as "site" would absorb the external lane and double-count
    // its rejects. Derive the site lane from lanes[0] when present.
    const siteReview = siteMeta.review.lanes ? siteMeta.review.lanes[0] : siteMeta.review;
    const siteRejects = (siteReview.rejects || []).map((r) => ({ ...r, lane: siteReview.task }));
    const extRejects = REJECTS_OF(verdicts, verdicts.task);
    review = {
      ...siteMeta.review,
      lanes: [
        {
          lane: "site (cognito pages)", task: siteReview.task,
          ruling: siteReview.ruling, reviewer: siteReview.reviewer,
          ruledUtc: siteReview.ruledUtc, evidenceBasis: siteReview.evidenceBasis,
          rowsApproved: siteReview.rowsApproved, rowsRejected: siteReview.rowsRejected,
          rejects: siteRejects,
        },
        {
          lane: "external-channels", task: verdicts.task,
          ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
          evidenceBasis: verdicts.evidenceBasis,
          rowsApproved: draft.mappings.length,
          rowsRejected: extRejects.length,
          rejects: extRejects,
        },
      ],
      rowsApproved: rows.length,
      rowsRejected: siteReview.rowsRejected + extRejects.length,
      rejects: [...siteRejects, ...extRejects],
      selfReviewNote:
        "External lane adjudicated by delegated self-review per owner chat 2026-11-09 "
        + "('For now, approve and review yourself'); site-lane rulings unchanged from the owner's P2 chat ruling.",
    };
  } else {
    const primaryRejects = (verdicts.rejects || []).map(({ lessonRef, video, spec, reason }) => ({ lessonRef, video, spec, reason }));
    review = {
      task: verdicts.task,
      ruledUtc: verdicts.ruledUtc,
      ruling: verdicts.source,
      reviewer: verdicts.reviewer,
      evidenceBasis: verdicts.evidenceBasis,
      rowsApproved: rows.length,
      rowsRejected: primaryRejects.length + (p2eVerdicts ? (p2eVerdicts.rejects || []).length : 0),
      rejects: p2eVerdicts ? [...primaryRejects, ...REJECTS_OF(p2eVerdicts, p2eVerdicts.task)] : primaryRejects,
    };
    if (p2eVerdicts) {
      review.lanes = [
        {
          lane: "external-channels (P2B/P2C/P2D)", task: verdicts.task,
          ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
          evidenceBasis: verdicts.evidenceBasis,
          rowsApproved: draft.mappings.length, rowsRejected: primaryRejects.length,
          rejects: primaryRejects,
        },
        {
          lane: "external-channels-p2e (physics-online)", task: p2eVerdicts.task,
          ruling: p2eVerdicts.source, reviewer: p2eVerdicts.reviewer, ruledUtc: p2eVerdicts.ruledUtc,
          evidenceBasis: p2eVerdicts.evidenceBasis,
          rowsApproved: p2eDraft.mappings.length, rowsRejected: (p2eVerdicts.rejects || []).length,
          rejects: REJECTS_OF(p2eVerdicts, p2eVerdicts.task),
        },
      ];
      review.selfReviewNote =
        "Both external lanes adjudicated by delegated self-review per owner chat 2026-11-09 "
        + "('For now, approve and review yourself'); the P2E lane adds PhysicsOnline "
        + "(gcsephysicsonline.com + alevelphysicsonline.com) under the same tightened binding rule.";
    }
  }

  const source = siteMeta
    ? {
        ...siteMeta.source,
        external: {
          provider: draft.source.provider,
          method: draft.source.method,
          enumeratedUtc: draft.source.enumeratedUtc,
        },
      }
    : {
        provider: draft.source.provider,
        label: draft.source.label ?? course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      };
  if (p2eDraft) {
    source.p2e = {
      provider: p2eDraft.source.provider,
      method: p2eDraft.source.method,
      enumeratedUtc: p2eDraft.source.enumeratedUtc,
    };
  }

  const content = {
    schema: "hub.video-map/1",
    course,
    qual: siteMeta ? siteMeta.qual : draft.qual,
    source,
    review,
    videos,
    mappings: rows,
    coverage,
    inputs: {
      spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      draft: {
        repo: "SyllabAI/syllabai-resources",
        path: `Videos/drafts/${course}/video-map.draft.external.json`,
        task: verdicts.task,
        reviewAppliedUtc: verdicts.ruledUtc,
      },
      ...(p2eDraft ? {
        p2e: {
          repo: "SyllabAI/syllabai-resources",
          path: `Videos/drafts/${course}/video-map.draft.external-p2e.json`,
          task: p2eVerdicts.task,
          reviewAppliedUtc: p2eVerdicts.ruledUtc,
        },
      } : {}),
    },
    generatedUtc: new Date().toISOString(),
  };
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");

  registry.courses[course] = {
    videos: coverage.videosTotal,
    mapped: coverage.videosMapped,
    shelf: siteMeta ? registry.courses[course]?.shelf ?? "b2-gcse-iedexcel" : null,
    lane: siteMeta ? "site+external-channels" : "external-channels",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();

  console.log(
    `${course}: SHIPPED specs ${coverage.specPointsMapped}/${coverage.specPointsTotal} · videos ${coverage.videosMapped}/${coverage.videosTotal} · rows ${coverage.mappingRows} (${coverage.byConfidence.high}H/${coverage.byConfidence.medium}M/${coverage.byConfidence.low}L) · 0 reviewed:false in content`
  );
}

// ================================================= P5 Cognito completion lane =====
// The unmapped remainder of the Cognito Edu channel pool (208 owner-reviewed
// rows) appended onto the five parent courses whose children inherit below.
// Runs BEFORE the P4 inherit section so child courses cascade through the
// committed containment map with the enriched parent rows (P5 rows are
// medium/low — the title-only posture the inherit gate requires). Second-lane
// shape mirrors P2F: upstream sections rewrite fresh, this section appends,
// a full re-run stays idempotent. Rejected videos stay out of videos[] and
// live in the verdicts ledger (owner-review-verdicts.p5.json).
const P5 = ["cie-a-level-biology-25", "cie-igcse-biology-23", "cie-igcse-chemistry-23", "cie-igcse-physics-23", "igcse-maths-a-18-higher"];
for (const course of P5) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p5.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p5.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p5 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p5 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p5 row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p5 row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p5 rows are spec rows — specs must be non-empty (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p5 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p5 spec ${code} not in spine (${m.video})`);
  }
  const haveKeys = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeys.has(k)) errors.push(`${course}: duplicate p5 row across union ${k}`);
    haveKeys.add(k);
  }
  const haveVids = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVids.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p5 video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecs = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVids = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecs.size,
    specPointsUnmapped: specByCode.size - allSpecs.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVids.size,
    videosUnmapped: content.videos.length - mappedVids.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p5Lane = {
    lane: "external-channels-p5 (cognito completion)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p5Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p5 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p5 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p5.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLane = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLane.includes("p5-cognito") ? baseLane : baseLane + " + p5-cognito",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p5 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} cognito completion rows) · 0 reviewed:false in content`
  );
}

// ================================================= P6 PhysicsOnline completion lane =====
// The unmapped remainder of the PhysicsOnline channel pool (113 owner-reviewed
// rows) appended onto the three physics parent courses whose children inherit
// below. Runs BEFORE the P4 inherit section so child courses cascade through
// the committed containment map with the enriched parent rows (P6 rows are
// medium/low — the title-only posture the inherit gate requires). Second-lane
// shape mirrors P5: upstream sections rewrite fresh, this section appends,
// a full re-run stays idempotent. Rejected videos stay out of videos[] and
// live in the verdicts ledger (owner-review-verdicts.p6.json).
const P6 = ["cie-a-level-physics-25", "cie-igcse-physics-23", "igcse-physics-19"];
for (const course of P6) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p6.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p6.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p6 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p6 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p6 row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p6 row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p6 rows are spec rows — specs must be non-empty (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p6 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p6 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP6 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP6.has(k)) errors.push(`${course}: duplicate p6 row across union ${k}`);
    haveKeysP6.add(k);
  }
  const haveVidsP6 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP6.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p6 video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP6 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP6 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP6.size,
    specPointsUnmapped: specByCode.size - allSpecsP6.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP6.size,
    videosUnmapped: content.videos.length - mappedVidsP6.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p6Lane = {
    lane: "external-channels-p6 (physicsonline completion)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p6Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p6 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p6 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p6.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP6 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP6.includes("p6-physicsonline") ? baseLaneP6 : baseLaneP6 + " + p6-physicsonline",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p6 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} physicsonline completion rows) · 0 reviewed:false in content`
  );
}

// ================================================= P7 remaining channel pools lane =====
// The unmapped remainder of four previously-mined channel pools (amoeba-sisters /
// freesciencelessons / malmesbury-education / doodlescience; P2B/P2C/P2D precedents)
// — 277 owner-reviewed rows onto the 12 science parent courses. The NINE
// non-inherit-child parents append here (BEFORE the P4 inherit loop) so their
// children cascade through the committed containment map; the THREE ial courses
// (ial-biology-18 / ial-chemistry-17 / ial-physics-19) are themselves inherit
// children — their files are rebuilt fresh by the inherit section — so they
// append AFTER it (P7B below, the P2F shape). Rows are medium/low — the
// title-only posture the inherit gate requires. Second-lane shape mirrors P5/P6:
// upstream sections rewrite fresh, this section appends, re-runs stay idempotent.
// Rejected videos stay out of videos[] and live in the verdicts ledger
// (owner-review-verdicts.p7.json).
const P7 = ["cie-a-level-biology-25", "cie-a-level-chemistry-25", "cie-a-level-physics-25",
            "cie-igcse-biology-23", "cie-igcse-chemistry-23", "cie-igcse-physics-23",
            "igcse-biology-19", "igcse-chemistry-19", "igcse-physics-19"];
const P7B = ["ial-biology-18", "ial-chemistry-17", "ial-physics-19"];
for (const course of P7) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p7.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p7.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p7 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p7 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p7 row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p7 row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p7 rows are spec rows — specs must be non-empty (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p7 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p7 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP7 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP7.has(k)) errors.push(`${course}: duplicate p7 row across union ${k}`);
    haveKeysP7.add(k);
  }
  const haveVidsP7 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP7.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p7 video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP7 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP7 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP7.size,
    specPointsUnmapped: specByCode.size - allSpecsP7.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP7.size,
    videosUnmapped: content.videos.length - mappedVidsP7.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p7Lane = {
    lane: "external-channels-p7 (remaining channel pools)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p7Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p7 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p7 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p7.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP7 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP7.includes("p7-channel-pools") ? baseLaneP7 : baseLaneP7 + " + p7-channel-pools",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p7 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} remaining-channel-pools rows) · 0 reviewed:false in content`
  );
}

// ================================================= P8 physics-trio honest-empty fill =====
// Owner anchor (chat 2026-11-13): "the ~50 specs still honest-empty on the physics
// trio". A re-adjudication micro-lane: the full 1,136-video pool remainder surfaced
// against the trio EMPTY spec points only (prior lanes adjudicated videos under
// per-course routing where empty-spec targets that lost the routing race were never
// individually dispositioned). 8 owner-reviewed rows fill 6 distinct specs; the
// 610-entry honest reject ledger lives in owner-review-verdicts.p8.json x3. The
// section appends BEFORE the P4 inherit loop (the P5/P6/P7 shape) so the trio's
// children cascade through the committed containment map.
const P8 = ["cie-a-level-physics-25", "cie-igcse-physics-23", "igcse-physics-19"];
for (const course of P8) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p8.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p8.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p8 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p8 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p8 row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p8 row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p8 rows are spec rows — specs must be non-empty (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p8 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p8 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP8 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP8.has(k)) errors.push(`${course}: duplicate p8 row across union ${k}`);
    haveKeysP8.add(k);
  }
  const haveVidsP8 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP8.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p8 video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP8 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP8 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP8.size,
    specPointsUnmapped: specByCode.size - allSpecsP8.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP8.size,
    videosUnmapped: content.videos.length - mappedVidsP8.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p8Lane = {
    lane: "external-channels-p8 (physics-trio honest-empty fill)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p8Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p8 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p8 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p8.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP8 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP8.includes("p8-trio-fill") ? baseLaneP8 : baseLaneP8 + " + p8-trio-fill",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p8 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} physics-trio-fill rows) · 0 reviewed:false in content`
  );
}

// ================================================= P9 Mr Hassaan's Maths Channel completion lane =====
// Owner chat 2026-11-13: "There is this channel call Mr Hassan's maths" -> recon ->
// "file as lane P9". The Mr Hassaan's Maths Channel pool (3,150 public uploads,
// 0 overlap with the shipped union) is paper-code native, so the lane runs the
// ANCHOR-GRANULARITY two-tier shape: Tier B course anchors bound by machine-checkable
// paper codes in titles (WMA11-14 -> ial pure 1-4, WME01/WST01, old-register WMA01/02
// C12/C34 spanning two units with one row per anchored course, CIE 9709 session codes
// and textual Paper-NN forms, CIE 0580 extended papers, Edexcel 4MA1/4MB/4PM) with
// method paper-code / confidence high / boardMismatch false / specs [] (zero spec
// weight, §4); Tier A spec rows for the uncoded teaching/tutorial pool under the
// tightened distinctive-token binding rule with a class-table judgment pass over
// every distinctive-candidate row (method llm-draft-external, medium/low,
// boardMismatch true). Honest skips: Edexcel GCE/9MA0 and OCR/AQA/MEI papers (§6 —
// a GCE paper is evidence about the GCE qualification, no such course in the spine),
// CIE O-Level 4037, no-vocabulary misc. This fills the honest-empty maths spine
// courses (ial-maths-20-pure-1..4, statistics-1, the CIE pure/p&s courses) that went
// empty at P4 precisely because no maths channel pool existed. NEW courses (no
// video-map file yet) are created fresh here; existing courses append (the P5 shape).
// Runs BEFORE the P4 inherit loop so 25-extended / a-18-higher children cascade.
// The two inherit-CHILD courses with P9 rows (cie-igcse-maths-25-core,
// igcse-maths-a-modular-24-higher-unit-1) append AFTER the loop in P9B below.
// ial-further-maths-18-further-pure-1 honestly takes 0 rows (all four routed videos
// were IGCSE-textbook misroutes, dropped in judgment — verdicts ledger is the record).
const P9 = [
  "ial-maths-20-pure-1", "ial-maths-20-pure-2", "ial-maths-20-pure-3", "ial-maths-20-pure-4",
  "ial-maths-20-statistics-1", "ial-maths-20-mechanics-1",
  "cie-a-level-maths-20-pure-1", "cie-a-level-maths-20-pure-2", "cie-a-level-maths-20-pure-3",
  "cie-as-maths-20-pure-1", "cie-as-maths-20-pure-2",
  "cie-a-level-maths-20-mechanics", "cie-as-maths-20-mechanics",
  "cie-a-level-maths-20-probability-and-statistics-1", "cie-a-level-maths-20-probability-and-statistics-2",
  "cie-as-maths-20-probability-and-statistics-1",
  "cie-igcse-maths-25-extended", "igcse-maths-a-18-higher", "igcse-maths-b-16", "igcse-further-maths-19",
];
const P9B = ["cie-igcse-maths-25-core", "igcse-maths-a-modular-24-higher-unit-1"];
for (const course of P9) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p9.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p9.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p9 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  let content;
  if (existsSync(contentPath)) {
    content = JSON.parse(readFileSync(contentPath, "utf8"));
    if (!content.review) errors.push(`${course}: existing content file has no review block`);
    if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
    if (errors.length) break;
  } else {
    content = {
      schema: "hub.video-map/1",
      course,
      qual: draft.qual,
      source: {
        provider: draft.source.provider,
        label: course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      },
      review: {
        task: verdicts.task,
        ruledUtc: verdicts.ruledUtc,
        ruling: verdicts.source,
        reviewer: verdicts.reviewer,
        evidenceBasis: verdicts.evidenceBasis,
        rowsApproved: 0,
        rowsRejected: (verdicts.rejects || []).length,
        rejects: REJECTS_OF(verdicts, verdicts.task),
      },
      videos: [],
      mappings: [],
      coverage: null,
      inputs: {
        spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      },
      generatedUtc: new Date().toISOString(),
    };
  }

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p9 rows — drop prior p9-lane rows (by video id) and the prior p9 lane
  // entry before re-appending, so a re-emit from post-p9 state is a no-op.
  const p9Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p9Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("mr-hassaans-maths completion")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p9 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p9 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p9 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p9 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p9 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p9 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p9 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p9 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p9 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p9 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p9 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p9 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP9 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP9.has(k)) errors.push(`${course}: duplicate p9 row across union ${k}`);
    haveKeysP9.add(k);
  }
  const haveVidsP9 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP9.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p9 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p9 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP9 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP9 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP9.size,
    specPointsUnmapped: specByCode.size - allSpecsP9.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP9.size,
    videosUnmapped: content.videos.length - mappedVidsP9.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p9Lane = {
    lane: "external-channels-p9 (mr-hassaans-maths completion)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p9Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p9 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p9 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p9.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP9 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP9.includes("p9-mrhassans") ? baseLaneP9 : baseLaneP9 + " + p9-mrhassans",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p9 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} mr-hassaans-maths rows) · 0 reviewed:false in content`
  );
}


// ================================================= P10 two-pool maths completion lane =====
// Owner chat 2026-11-13: recon of two maths channels -> "lane P10".
//   MrArnoldsMaths (UCwa84m5RqSJEkP9pYdeDYnw, 437 uploads) + Maths Deity
//   (UCODyYjai6abd1N5KGc1KacQ, 353 uploads), 0 overlap with the shipped union.
// Maths Deity is IAL module-native: Tier B course anchors by machine-checkable
// module codes in titles ("Edexcel IAL P1..P4 <session> Exam Paper", "Practise
// Paper n", "Edexcel style Pn Practise paper", "hardest questions (on|from)
// (Edexcel IAL) Pn/Mn/Sn") with method paper-code / confidence high /
// boardMismatch false / specs [] (zero spec weight, §4); Tier A spec rows from
// the unit.section marker tutorials routed P1-P4 -> pure-1..4, M1/M2 ->
// mechanics-1/2, S1/S2 -> statistics-1/2, FP1 -> further-pure-1, bound by
// explicit-code class tables over the distinctive-token pre-pass; module-
// structured rows may bind at the disclosed higher title-only bar (confidence
// low, P4 cross-subject-style) where the small dense module spines make df<=3
// structurally unable to discriminate. MrArnoldsMaths is a legacy Edexcel
// GCSE/GCE channel: its GCSE-paper and GCE-core pools are honest no-target
// skips (§6 — qualifications not in the spine); its 22 GCSE topic tutorials
// bind Tier A onto igcse-maths-a-18-higher (inherit PARENT — five children
// cascade at build time). Honest no-targets recorded in the route ledger:
// 260 legacy 1MA0 papers, 44 "Core Maths" GCE core-series tutorials, 26 GCE
// C1-C4/applied, 10 other-board, 27 FP2 (no further-pure-2 course in the
// spine, disclosed). NEW courses (statistics-2, further-pure-1) are created
// fresh here; existing courses append (the P5 shape). Runs BEFORE the P4
// inherit loop so a-18-higher children cascade.
const P10 = [
  "ial-maths-20-pure-1", "ial-maths-20-pure-2", "ial-maths-20-pure-3", "ial-maths-20-pure-4",
  "ial-maths-20-mechanics-1", "ial-maths-20-mechanics-2",
  "ial-maths-20-statistics-1", "ial-maths-20-statistics-2",
  "ial-further-maths-18-further-pure-1", "igcse-maths-a-18-higher",
];
for (const course of P10) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p10.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p10.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p10 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  let content;
  if (existsSync(contentPath)) {
    content = JSON.parse(readFileSync(contentPath, "utf8"));
    if (!content.review) errors.push(`${course}: existing content file has no review block`);
    if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
    if (errors.length) break;
  } else {
    content = {
      schema: "hub.video-map/1",
      course,
      qual: draft.qual,
      source: {
        provider: draft.source.provider,
        label: course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      },
      review: {
        task: verdicts.task,
        ruledUtc: verdicts.ruledUtc,
        ruling: verdicts.source,
        reviewer: verdicts.reviewer,
        evidenceBasis: verdicts.evidenceBasis,
        rowsApproved: 0,
        rowsRejected: (verdicts.rejects || []).length,
        rejects: REJECTS_OF(verdicts, verdicts.task),
      },
      videos: [],
      mappings: [],
      coverage: null,
      inputs: {
        spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      },
      generatedUtc: new Date().toISOString(),
    };
  }

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p10 rows — drop prior p10-lane rows (by video id) and the prior p10 lane
  // entry before re-appending, so a re-emit from post-p10 state is a no-op.
  const p10Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p10Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("two-pool maths completion")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p10 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p10 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p10 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p10 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p10 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p10 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p10 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p10 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p10 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p10 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p10 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p10 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP10 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP10.has(k)) errors.push(`${course}: duplicate p10 row across union ${k}`);
    haveKeysP10.add(k);
  }
  const haveVidsP10 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP10.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p10 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p10 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP10 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP10 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP10.size,
    specPointsUnmapped: specByCode.size - allSpecsP10.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP10.size,
    videosUnmapped: content.videos.length - mappedVidsP10.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p10Lane = {
    lane: "external-channels-p10 (two-pool maths completion: mrarnoldsmaths + mathsdeity)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p10Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p10 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p10 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p10.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP10 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP10.includes("p10-two-pools") ? baseLaneP10 : baseLaneP10 + " + p10-two-pools",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p10 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} two-pool rows) · 0 reviewed:false in content`
  );
}

// ================================================= P11 multi-cluster uncovered-course lane =====
// Owner chat 2026-11-13: recon of 14 channels across the 10 uncovered subject
// clusters -> "lane P11". Fourteen pools (3,116 uploads, 0 overlap with the
// shipped union): EnhanceTuition (CIE 9708 econ + 9706 accounting), Yi
// MakesItEasy (CIE 0460 geo / 0450 business / Further Maths CP1), Cambridge
// IGCSE/AS/A Study Materials (0450 + 0417 chapter series), James Gan (9618 CS +
// 9702 physics + 9709 maths), IGCSE Online (0455/0478/0620/0625/0580 chapter
// series), IGCSE Computer Science (0478 topical), Purple Shirt History (0470),
// Mindful Maths (IAL D1 WDM11 course + WMA11-14/4MA1 paper walkthroughs),
// Cambridge Accounting + AR Accounting (0452/9706), EVM With Dr Mohamed Saber
// (0680), Mr Salles (CIE 0500/0522 English + Edexcel register), The iGCSE
// Geographer (0460). EconplusDal (760, UK GCE econ) is an honest no-target
// pool (no Edexcel econ qualification in the spine, §6, disclosed). 33 Tier B
// syllabus/paper-code anchors (9708/41, 0455/0620 session papers, WDM11,
// WMA11-14, 4MA1) + 583 Tier A spec rows via the distinctive-token pre-pass,
// explicit-code class tables, section-marker narrowing and per-row
// re-adjudication; 439/439 oEmbed author==channel-of-record; honest skips
// 2,466. Three courses re-adjudicated course-level to honest unmapped
// (igcse-history-17, cie-igcse-history-18, igcse-economics-17 — degenerate
// single-token binds on review). NEW uncovered courses are created fresh here;
// existing covered courses append (the P5 shape). Runs BEFORE the P4 inherit
// loop so a-18-higher children cascade; the inherit-child cie-as-physics-25
// appends in P11B after the inherit loop (the P7B shape).
const P11 = [
  "cie-a-level-accounting-21", "cie-a-level-computer-science-19", "cie-a-level-economics-23",
  "cie-a-level-physics-25",
  "cie-as-accounting-21", "cie-as-computer-science-19",
  "cie-igcse-accounting-21", "cie-igcse-accounting-25", "cie-igcse-business-23", "cie-igcse-business-25",
  "cie-igcse-chemistry-23", "cie-igcse-computer-science-23", "cie-igcse-economics-20", "cie-igcse-economics-25",
  "cie-igcse-english-language-20", "cie-igcse-english-language-25", "cie-igcse-environmental-management-25",
  "cie-igcse-geography-20", "cie-igcse-geography-25", "cie-igcse-ict-21", "cie-igcse-physics-23",
  "ial-further-maths-18-further-pure-1", "ial-maths-20-decision-1",
  "ial-maths-20-pure-1", "ial-maths-20-pure-2", "ial-maths-20-pure-3", "ial-maths-20-pure-4",
  "ial-maths-20-statistics-1",
  "igcse-business-19", "igcse-geography-19", "igcse-ict-17", "igcse-maths-a-18-higher",
];
for (const course of P11) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p11.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p11.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p11 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  let content;
  if (existsSync(contentPath)) {
    content = JSON.parse(readFileSync(contentPath, "utf8"));
    if (!content.review) errors.push(`${course}: existing content file has no review block`);
    if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
    if (errors.length) break;
  } else {
    content = {
      schema: "hub.video-map/1",
      course,
      qual: draft.qual,
      source: {
        provider: draft.source.provider,
        label: course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      },
      review: {
        task: verdicts.task,
        ruledUtc: verdicts.ruledUtc,
        ruling: verdicts.source,
        reviewer: verdicts.reviewer,
        evidenceBasis: verdicts.evidenceBasis,
        rowsApproved: 0,
        rowsRejected: (verdicts.rejects || []).length,
        rejects: REJECTS_OF(verdicts, verdicts.task),
      },
      videos: [],
      mappings: [],
      coverage: null,
      inputs: {
        spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      },
      generatedUtc: new Date().toISOString(),
    };
  }

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p11 rows — drop prior p11-lane rows (by video id) and the prior p11 lane
  // entry before re-appending, so a re-emit from post-p11 state is a no-op.
  const p11Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p11Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("multi-cluster uncovered-course")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p11 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p11 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p11 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p11 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p11 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p11 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p11 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p11 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p11 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p11 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p11 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p11 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP11 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP11.has(k)) errors.push(`${course}: duplicate p11 row across union ${k}`);
    haveKeysP11.add(k);
  }
  const haveVidsP11 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP11.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p11 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p11 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP11 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP11 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP11.size,
    specPointsUnmapped: specByCode.size - allSpecsP11.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP11.size,
    videosUnmapped: content.videos.length - mappedVidsP11.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p11Lane = {
    lane: "external-channels-p11 (multi-cluster uncovered-course lane: fourteen channel pools)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p11Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p11 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p11 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p11.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP11 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP11.includes("p11-multicluster") ? baseLaneP11 : baseLaneP11 + " + p11-multicluster",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p11 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} multi-cluster rows) · 0 reviewed:false in content`
  );
}

// ================================================= P12 narrow CIE cluster lane =====
// Owner chat 2026-11-13: "run P12" after the P11 exit census left 16 honest-empty
// courses. Narrow scope per the owner-approved recommendation: hunt ONLY the
// clusters where CIE-native channels plausibly exist — 9609 AS+A business (2
// courses), 9696 A-level geography, 8291 AS environmental management, 8021 AS
// general paper — and DECLARE the Edexcel English/history/accounting/econ units
// and RS terminal honest-empty. Eleven pools (3,642 uploads, 0 overlap with the
// shipped union): Cambridge Business Essentials, BizEdMadeSimple, Alt Academy,
// The Teaching Student (9609), The Geography Academy (9696 structured unit
// course), Virtual Pathways + Polymath Institute (8291), Mini Lessons, English
// with Ms Irum, Ace The Exam, Miss Cutu (8021). 6 Tier B session/paper-code
// anchors (9609/42|22|12 O/N/26 predictions; 8021 GP session papers) + 113 Tier A
// spec rows via the deduped distinctive-token rule and the four-gate topic-lecture
// class (verbatim / multi-uniq / title-token / title-pair — full-topic lectures bind
// their topic's SPEC_POINTs as ONE multi-spec row at confidence low, disclosed per
// row); N.M section-marker narrowing; oEmbed 119/119 author_url == channel-of-record;
// honest skips 304 (technique/guidance registers, generic mentions, out-of-lane
// IGCSE registers, channel-internal unit numbering). Degenerate single-generic-token
// binds ("issues"/"changing"/"rural") re-adjudicated to honest skips on review.
// NEW uncovered courses created fresh here (the P11 shape); runs BEFORE the P4
// inherit loop; no P12B post-inherit section (no inherit-child takes P12 rows).
const P12 = [
  "cie-as-business-23", "cie-a-level-business-23", "cie-a-level-geography-21",
  "cie-as-environmental-management-20", "cie-as-english-general-paper-21",
];
for (const course of P12) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p12.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p12.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p12 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  let content;
  if (existsSync(contentPath)) {
    content = JSON.parse(readFileSync(contentPath, "utf8"));
    if (!content.review) errors.push(`${course}: existing content file has no review block`);
    if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
    if (errors.length) break;
  } else {
    content = {
      schema: "hub.video-map/1",
      course,
      qual: draft.qual,
      source: {
        provider: draft.source.provider,
        label: course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      },
      review: {
        task: verdicts.task,
        ruledUtc: verdicts.ruledUtc,
        ruling: verdicts.source,
        reviewer: verdicts.reviewer,
        evidenceBasis: verdicts.evidenceBasis,
        rowsApproved: 0,
        rowsRejected: (verdicts.rejects || []).length,
        rejects: REJECTS_OF(verdicts, verdicts.task),
      },
      videos: [],
      mappings: [],
      coverage: null,
      inputs: {
        spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      },
      generatedUtc: new Date().toISOString(),
    };
  }

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p12 rows — drop prior p12-lane rows (by video id) and the prior p12 lane
  // entry before re-appending, so a re-emit from post-p12 state is a no-op.
  const p12Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p12Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("narrow CIE cluster lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p12 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p12 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p12 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p12 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p12 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p12 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p12 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p12 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p12 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p12 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p12 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p12 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP12 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP12.has(k)) errors.push(`${course}: duplicate p12 row across union ${k}`);
    haveKeysP12.add(k);
  }
  const haveVidsP12 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP12.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p12 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p12 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP12 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP12 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP12.size,
    specPointsUnmapped: specByCode.size - allSpecsP12.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP12.size,
    videosUnmapped: content.videos.length - mappedVidsP12.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p12Lane = {
    lane: "external-channels-p12 (narrow CIE cluster lane: 9609 business / 9696 geography / 8291 EM / 8021 GP)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p12Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p12 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p12 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p12.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP12 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP12.includes("p12-cie-narrow") ? baseLaneP12 : baseLaneP12 + " + p12-cie-narrow",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p12 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} narrow-cluster rows) · 0 reviewed:false in content`
  );
}

// ================================================= P13 Alt Academy family lane =====
// Owner chat 2026-11-14: "file it as lane P13". One brand, nine channels: the CAIE-native
// multi-subject hub @altacademyorg (UCTgPevMIji1ZyP4IPhmwDsQ, 685 uploads) plus eight
// subject channels (chemistry 22, economics 78, maths 77, physics 47, biology 9,
// psychology 14, accounting 53; the business subject channel IS the P12 pool — 75 — not
// re-inventoried). 985 uploads, 0 intra-family overlap, 0 overlap with the shipped union.
// 24 Tier B session/paper-code anchors (CIE paper-number routing per subject: maths
// P1/P2/P3/P4(M1)/P5(S1)/P6(S2), sciences papers 1-3 AS / 4-5 A2, econ/accounting/business
// by paper level; maths shared units anchored to BOTH the AS and A-level course) + 626
// Tier A spec rows: the dominant class is the section-name binding — the Alt Academy format
// "Topic | Section | register" names the syllabus section verbatim in a pipe-field, and
// that TOPIC/SUBTOPIC's SPEC_POINTs bind as ONE multi-spec row at confidence low (verbatim
// field-equality gate, node norm >= 8 chars, SUBTOPIC preferred); four-gate topic lectures
// (verbatim/multi-uniq/title-token/title-pair), N.M section-marker narrowing,
// distinctive-token binds (df<=3) and maths unit-token routing (S2/S1/M1/P1/P2/P3 to the
// spine's unit courses, shared units bound to BOTH the AS and A-level course) complete the
// ladder. oEmbed 587/587 author_url == channel-of-record (0 mismatch, 0 dead). Honest
// skips 310 (guidance/advice/marketing registers, the O-Level register, meta videos, CIE
// 9990 psychology — no spine course, honest no-target — and 2 degenerate generic-token
// binds re-adjudicated to skips on review). 17 pre-inherit courses here; the AS inherit
// children with direct rows (cie-as-chemistry-25, cie-as-physics-25) append in P13B after
// the inherit loop (the P11B shape).
const P13 = [
  "cie-a-level-accounting-21", "cie-a-level-biology-25", "cie-a-level-business-23",
  "cie-a-level-chemistry-25", "cie-a-level-economics-23",
  "cie-a-level-maths-20-mechanics", "cie-a-level-maths-20-probability-and-statistics-1",
  "cie-a-level-maths-20-probability-and-statistics-2", "cie-a-level-maths-20-pure-1",
  "cie-a-level-maths-20-pure-3", "cie-a-level-physics-25",
  "cie-as-accounting-21", "cie-as-business-23",
  "cie-as-maths-20-mechanics", "cie-as-maths-20-probability-and-statistics-1",
  "cie-as-maths-20-pure-1", "cie-as-maths-20-pure-2",
];
for (const course of P13) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p13.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p13.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p13 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  if (!existsSync(contentPath))
    throw new Error(`${course}: p13 targets only existing covered courses — content file missing`);
  const content = JSON.parse(readFileSync(contentPath, "utf8"));
  if (!content.review) errors.push(`${course}: existing content file has no review block`);
  if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
  if (errors.length) break;

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p13 rows — drop prior p13-lane rows (by video id) and the prior p13 lane
  // entry before re-appending, so a re-emit from post-p13 state is a no-op.
  const p13Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p13Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("Alt Academy family lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p13 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p13 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p13 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p13 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p13 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p13 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p13 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p13 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p13 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p13 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p13 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p13 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP13 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP13.has(k)) errors.push(`${course}: duplicate p13 row across union ${k}`);
    haveKeysP13.add(k);
  }
  const haveVidsP13 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP13.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p13 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p13 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP13 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP13 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP13.size,
    specPointsUnmapped: specByCode.size - allSpecsP13.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP13.size,
    videosUnmapped: content.videos.length - mappedVidsP13.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p13Lane = {
    lane: "external-channels-p13 (Alt Academy family lane: 9701/9708/9709/9702/9700/9706/9609 CIE-native hub + 8 subject channels)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p13Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p13 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p13 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p13.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP13 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP13.includes("p13-alt-academy") ? baseLaneP13 : baseLaneP13 + " + p13-alt-academy",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p13 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} alt-academy rows) · 0 reviewed:false in content`
  );
}

// ================================================= P14 channel recon judgment lane =====
// Owner chat 2026-11-16 (the ~31-channel recon) -> 2026-11-17 "Proceed" (= file it as
// P14) -> 2026-11-17 "run the P14 judgment lane". Twelve judgment pools (T1 x10 + T2 x2,
// 18,005 of the 24,395 uploads inventoried at filing; 0 overlap with the shipped union and
// all prior lane inventories) + the Allery-CIE re-adjudication group (41 candidates
// REPRODUCED over the P2F pool of record, 26 shipped). 3,138 owner-reviewed rows onto 34
// courses: 1,012 Tier B paper-code anchors (method paper-code, high, boardMismatch false,
// zero spec weight) + 2,126 spec rows (the P13 ladder extended: section-marker N.M,
// verbatim section-name binding over pipe/dash fields, distinctive-token df<=3, four-gate
// topic lectures; 255 medium / 1,871 low). Laws of record added on top of the P13 ladder:
// CIE paper-number routing incl. the compact ON/MJ/FM session forms and the 9701_w23_qp_42
// paper-store pattern (sciences 1-3 AS / 4-5 A2; 9618 1-2 AS / 3-4 A-level); 0580 papers
// 2/4 -> extended, 1/3 -> core (the P9 law; Zainematics spine-code precedence over O-Level
// branding — 405/411 + 188/188 dual-coded titles route, the O-Level-only remainder skips);
// WMA01 C12/C34 IAL-legacy composites -> two units each (124 ExamSolutions anchors); IAL
// chemistry "Unit N <session>" unit-paper anchors (the P11 W-code analog — 73 Assil
// anchors onto ial-chemistry-17, the spine's biggest deficit at 44/319). ExamSolutions
// bare GCE session walkthroughs SKIP per ANCHOR-GRANULARITY section 6 (the P9 precedent —
// no GCE course in the spine; ~4,500 honest skips). Mega Lecture no-code "AS/A2 <subject>"
// class series routes under the P13 register law (promo strings riding on teaching titles
// do NOT trip the guidance gate). CK / Sir Faizan no-code 9702 teaching series route by
// pool-level physics register (recon-approved). IGCSESUCCESS FLE 0500 register rows bind
// the english-language-20/25 pair; the 0475 literature series is RESERVED (9 titles,
// pending the owner lit-21 decision) — not routed, not skipped. Identity: oEmbed
// 2,900/2,900 unique videos author_url == channel-of-record (0 mismatch, 0 dead; 1
// thumbnail-liveness fallback per the P2D law — XrTzkSfaJBI, oEmbed 401, thumb 200).
// Honest skips 21,527 ledgered by class; every one of the 24,486 dispositions
// (18,046 judgment-pool + 41 Allery + 6,390 NT pool-level + 9 reserved) appears exactly
// once (0 routed-vs-skip collisions, machine-checked in the judgment run). 29 courses
// append here BEFORE the P4 inherit loop (their parent rows cascade); the five P4
// inherit CHILDREN with direct P14 rows (cie-as-biology-25, cie-as-chemistry-25,
// cie-as-physics-25, cie-igcse-maths-25-core, ial-chemistry-17 — scripts/p14/
// p14-courses.json is the committed partition of record) append AFTER the loop in P14B
// below (the P11B/P13B shape).
const P14 = [
  "cie-a-level-biology-25", "cie-a-level-chemistry-25", "cie-a-level-computer-science-19",
  "cie-a-level-maths-20-mechanics", "cie-a-level-maths-20-probability-and-statistics-1",
  "cie-a-level-maths-20-probability-and-statistics-2", "cie-a-level-maths-20-pure-1",
  "cie-a-level-maths-20-pure-3", "cie-a-level-physics-25",
  "cie-as-computer-science-19", "cie-as-maths-20-mechanics",
  "cie-as-maths-20-probability-and-statistics-1", "cie-as-maths-20-pure-1",
  "cie-as-maths-20-pure-2", "cie-igcse-chemistry-23", "cie-igcse-computer-science-23",
  "cie-igcse-english-language-20", "cie-igcse-english-language-25",
  "cie-igcse-further-maths-additional-maths-25", "cie-igcse-maths-25-extended",
  "cie-igcse-physics-23", "ial-maths-20-pure-1", "ial-maths-20-pure-2",
  "ial-maths-20-pure-3", "ial-maths-20-pure-4", "igcse-biology-19", "igcse-chemistry-19",
  "igcse-maths-a-18-higher", "igcse-physics-19",
];
const P14_LANE_NAME = "external-channels-p14 (channel recon judgment lane: ETphysics 9702 session walkthroughs; Prosperity Academy CIE SOLVED 9702/9701/9700; Dr Hanaa Assil IAL chemistry unit papers; Zainematics 0580/9709/0606/9618; Craig'n'Dave CAMBRIDGE 0478 series; Science with Hazel Edexcel-IGCSE; Mega Lecture CIE aggregator; ExamSolutions IAL-legacy composites; Sir Faizan Pasha + CK A-level Physics 9702; IGCSESUCCESS FLE 0500; MrAstburyMaths 4MA1; + the Allery-CIE re-adjudication group)";
for (const course of P14) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p14.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p14.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p14 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  if (!existsSync(contentPath))
    throw new Error(`${course}: p14 targets only existing covered courses — content file missing`);
  const content = JSON.parse(readFileSync(contentPath, "utf8"));
  if (!content.review) errors.push(`${course}: existing content file has no review block`);
  if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
  if (errors.length) break;

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p14 rows — drop prior rows by video id and the prior p14 lane entry before
  // re-appending, so a re-emit from post-p14 state is a no-op.
  const p14Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p14Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("channel recon judgment lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p14 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p14 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p14 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p14 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p14 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p14 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p14 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p14 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p14 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p14 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p14 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p14 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP14 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP14.has(k)) errors.push(`${course}: duplicate p14 row across union ${k}`);
    haveKeysP14.add(k);
  }
  const haveVidsP14 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP14.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p14 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p14 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP14 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP14 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP14.size,
    specPointsUnmapped: specByCode.size - allSpecsP14.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP14.size,
    videosUnmapped: content.videos.length - mappedVidsP14.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p14Lane = {
    lane: P14_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p14Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p14 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p14 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p14.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP14 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP14.includes("p14-channel-recon") ? baseLaneP14 : baseLaneP14 + " + p14-channel-recon",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p14 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} channel-recon rows) · 0 reviewed:false in content`
  );
}


// ================================================= P15 discovery judgment lane =====
// Owner 2026-11-18: "How about you search for channels and videos to map?" -> the gap-targeted
// discovery sweep (scripts/p15/sweep.json: 24 gap clusters, 231 channels harvested, 208 new)
// -> 19 pools filed (resources PR #358: 5,591 uploads, 0 overlap vs the shipped union 8,783
// incl. P14 AND all prior lane inventories 38,773 AND 0 intra-P15) -> owner "Continue working"
// 2026-11-18 = run the lane. 18 judgment pools (T1 x14 + T2 x4; claires-notes RESERVED — the
// 0475 lit register folds into the lit-21 owner decision point with the IGCSESUCCESS 9).
// 1,562 owner-reviewed rows onto 32 courses: 1,033 Tier B paper-code anchors (method
// paper-code, high, zero spec weight) + 529 spec rows (the P13/P14 ladder: section-marker N.M,
// verbatim section-name binding, distinctive-token df<=3, four-gate topic lectures). New Tier B
// laws of record on top of P14: CIE IGCSE sciences 0610/0620/0625 session/paper registers;
// 0654/0653 shared-paper anchors binding all three sciences of the family (the P13 shared-unit
// double-binding precedent); 0417/4IT0 ICT dual register; 4MA1 maths-A higher/foundation/
// modular-24-unit routing; 0606; 0452/0455/0680/8291/0460/4GE0/0500 shared-code pairs bound to
// both syllabus-year courses (disclosed); IAL WPH/WBI/WCH "Unit N <session>" unit-paper anchors
// (the P14 Assil law analog); 9708. Identity: oEmbed 1,365/1,365 routed videos author_url ==
// channel-of-record via UC id (0 mismatch, 0 dead, 0 thumb fallbacks). Honest skips 3,983
// ledgered by class with exactly-once disposition of all 5,591 accounts (routed + skips + 243
// RESERVED). 21 courses append here BEFORE the P4 inherit loop (their parent rows cascade); the
// 11 P4 inherit CHILDREN with direct P15 rows (scripts/p15/p15-courses.json is the committed
// partition of record) append AFTER the loop in P15B below (the P11B/P13B/P14B shape).
const P15 = [
  "cie-a-level-economics-23",
  "cie-as-environmental-management-20",
  "cie-igcse-accounting-21",
  "cie-igcse-accounting-25",
  "cie-igcse-biology-23",
  "cie-igcse-chemistry-23",
  "cie-igcse-economics-20",
  "cie-igcse-economics-25",
  "cie-igcse-english-language-20",
  "cie-igcse-english-language-25",
  "cie-igcse-environmental-management-25",
  "cie-igcse-further-maths-additional-maths-25",
  "cie-igcse-geography-20",
  "cie-igcse-geography-25",
  "cie-igcse-ict-21",
  "cie-igcse-physics-23",
  "igcse-biology-19",
  "igcse-chemistry-19",
  "igcse-geography-19",
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
];
const P15_LANE_NAME = "external-channels-p15 (discovery judgment lane: chem bio by Hosni \u2014 the sweep's densest find over the two biggest residual gaps, 0610 x342 + WBI x213; CAIE made easier + Learn Today IGCSE + Science and Stuff for the 0610/0620/0625/0654/0653 registers; Nicos Paphitis 0417 x121; Mark Harrison Ed-IGCSE ICT/CS x93 + 0417 x58; The Math Pad 4MA1 x197 + Libra Maths 4MA1 x127 + 0606 x63; Gilbert Phoon + Shawn Hew 0606/0620; Doctor No Does Science WPH x74 \u2014 the P14 Assil law analog; Taughtly 0500 x69; Dr. Maria Emam 0680 x55 + Everything E.M. 0680 x13; GEO-HACKS 0460 x37; Keen Mindz 0452 x64 at 100% register; Learn Economics with Anjuli 0455 + 9708; Belal Sir Ed-IGCSE chem/bio + 0620 with the AQA remainder skipped)";
for (const course of P15) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p15.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p15.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p15 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  if (!existsSync(contentPath))
    throw new Error(`${course}: p15 targets only existing covered courses — content file missing`);
  const content = JSON.parse(readFileSync(contentPath, "utf8"));
  if (!content.review) errors.push(`${course}: existing content file has no review block`);
  if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
  if (errors.length) break;

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p15 rows — drop prior rows by video id and the prior p15 lane entry before
  // re-appending, so a re-emit from post-p15 state is a no-op.
  const p15Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p15Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("discovery judgment lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p15 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p15 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p15 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p15 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p15 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p15 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p15 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p15 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p15 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p15 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p15 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p15 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP15 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP15.has(k)) errors.push(`${course}: duplicate p15 row across union ${k}`);
    haveKeysP15.add(k);
  }
  const haveVidsP15 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP15.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p15 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p15 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP15 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP15 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP15.size,
    specPointsUnmapped: specByCode.size - allSpecsP15.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP15.size,
    videosUnmapped: content.videos.length - mappedVidsP15.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p15Lane = {
    lane: P15_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p15Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p15 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p15 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p15.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP15 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP15.includes("p15-discovery") ? baseLaneP15 : baseLaneP15 + " + p15-discovery",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p15 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} discovery rows, pre-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P17 gap-profile judgment lane =====
// Owner 2026-11-20: "P17 profile" (the next search round after P15/P16) -> the
// fresh residual profile at main (scripts/p17/gap_profile_p17.json: 3,668 unmapped
// of 10,814) -> 24 gap clusters / 75 code-targeted queries -> 292 channels -> the
// register gate -> 21 pools filed (resources PR #360: 8,927 uploads, 0 overlap vs
// the shipped union 10,248 incl. P15+P16 AND all prior lane inventories 44,364 AND
// 0 intra-P17) -> owner "run P17 judgment" 2026-11-20. 2,574 owner-reviewed rows
// onto 36 courses: 1,185 Tier B paper-code anchors (method paper-code, high, zero
// spec weight) + 1,389 spec rows (the P13/P15 ladder + the P16 Class W predicate
// with the disclosed P17 amendment: possessive Author-Work extraction and
// hashtag-suffixed quote lookahead). New Tier B laws of record on top of P15: the
// Pearson-pipe IAL register ('A level | subject | Unit N | session | Pearson
// Edexcel' — chem-bio-math-revision-hub x171 unit-paper anchors, the P14 Assil law
// extended); 4GE1 International GCSE Geography A; 4IT1 ICT; 4MB1 maths-B; the 4WM1/
// 4WM2 modular-maths paper codes + 4XM; 0607 international maths (ext+core dual);
// 4BS1 business; 9609 -> the AS+A2 business pair (shared-code, disclosed); 0450;
// Ed-IGCSE sciences 4CH1/4BI1/4PH1/4SD0 + modular chemistry 4WCH1/4WCH2; 0606 with
// the disclosed 4037-dual-branding precedence. Honest register calls of record:
// wilson-chong is the 2012-era UK GCSE modular register (1MA0 — NOT the 2024 4XM
// IGCSE; 0 binds), nevdoes-econ carries no 9708 codes (3 ladder binds), first-rate-
// tutors and gcse-ready's lit families are UK GCSE English Literature (0 CIE 0475),
// business-teacher-t is Edexcel UK A-level business (0 codes), mathman's 171 9709
// titles SKIP per ANCHOR-GRANULARITY §6 (the P9 precedent). Identity: oEmbed
// 2,474/2,474 routed videos author_url == channel-of-record via UC id (0 mismatch,
// 0 dead, 0 thumb fallbacks). Honest skips 6,453 ledgered by class with
// exactly-once disposition of all 8,927 accounts (0 collisions). 21 courses append
// here BEFORE the P4 inherit loop; the 15 P4 inherit CHILDREN with direct P17 rows
// (scripts/p17/p17-courses.json is the committed partition of record) append AFTER
// the loop in P17B below (the P11B/P13B/P14B/P15B shape).
const P17 = [
  "cie-a-level-business-23",
  "cie-a-level-economics-23",
  "cie-as-business-23",
  "cie-igcse-biology-23",
  "cie-igcse-business-23",
  "cie-igcse-business-25",
  "cie-igcse-chemistry-23",
  "cie-igcse-economics-20",
  "cie-igcse-economics-25",
  "cie-igcse-english-literature-21",
  "cie-igcse-further-maths-additional-maths-25",
  "cie-igcse-geography-20",
  "cie-igcse-physics-23",
  "igcse-biology-19",
  "igcse-business-19",
  "igcse-chemistry-19",
  "igcse-geography-19",
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
  "igcse-maths-b-16",
  "igcse-physics-19",
];
const P17_LANE_NAME = "external-channels-p17 (gap-profile judgment lane: the corrected-code sweep over the fresh post-P15/P16 residual \u2014 4GE1/4IT1/4XM/4WM/4MB1/4CH1/4SD0/4WCH registers where the P15 queries carried the old codes; the Pearson-pipe IAL unit-session family; the 4BS1/9609 business pair; the P16 Class W predicate with the disclosed P17 possessive/hashtag amendment; the honest register calls: wilson-chong 2012 UK GCSE modular 0-bind, nevdoes-econ no-code 3 binds, first-rate/gcse-ready lit = UK GCSE, mathman 9709 §6 skips)";
for (const course of P17) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p17.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p17.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p17 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  if (!existsSync(contentPath))
    throw new Error(`${course}: p17 targets only existing covered courses — content file missing`);
  const content = JSON.parse(readFileSync(contentPath, "utf8"));
  if (!content.review) errors.push(`${course}: existing content file has no review block`);
  if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
  if (errors.length) break;

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p17 rows — drop prior rows by video id and the prior p17 lane entry before
  // re-appending, so a re-emit from post-p17 state is a no-op.
  const p17Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p17Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("gap-profile judgment lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p17 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p17 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p17 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p17 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p17 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p17 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p17 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p17 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p17 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p17 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p17 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p17 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP17 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP17.has(k)) errors.push(`${course}: duplicate p17 row across union ${k}`);
    haveKeysP17.add(k);
  }
  const haveVidsP17 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP17.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p17 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p17 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP17 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP17 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP17.size,
    specPointsUnmapped: specByCode.size - allSpecsP17.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP17.size,
    videosUnmapped: content.videos.length - mappedVidsP17.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p17Lane = {
    lane: P17_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p17Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p17 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p17 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p17.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP17 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP17.includes("p17-gap-profile") ? baseLaneP17 : baseLaneP17 + " + p17-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p17 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} gap-profile rows, pre-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P18 gap-profile judgment lane =====
// The P18 gap-profile sweep (scripts/p18/gap_profile_p18.json: 3,268 unmapped of
// 10,814 at hub cb0f9c3f) -> 24 gap clusters / 69 code-targeted queries -> 299
// channels -> the register gate -> 21 pools filed (resources PR #362: 5,843
// uploads, 0 overlap vs the shipped union 12,722 incl. P17 AND all prior lane
// inventories 53,291 AND 0 intra-P18) -> owner "run P18 judgment" 2026-11-20.
// 1,943 owner-reviewed rows onto 41 courses: 1,433 Tier B paper-code anchors
// (method paper-code, high, zero spec weight) + 510 spec rows (the P13/P15
// ladder + the P16 Class W predicate with the disclosed P18 suffix-collision
// ledger). New Tier B laws of record on top of P17: 4PM0/4PM1 Edexcel IGCSE
// Further Pure (igcse-further-maths-19); 8021 General Paper
// (cie-as-english-general-paper-21); CIE A-level sciences 9700/9701/9702
// paper-number routing (papers 1-3 AS / 4-5 A2, the P13/P14 law); 0580
// paper-number routing (papers 2/4 extended vs 1/3 core, code-required, the
// P9/P14 law) with the generalized spine-code precedence over O-Level branding
// (the P14 zainematics law: 4024/2281/5090/7707 duals exempt when a spine-code
// token is present); the International-GCSE-ICT register text. Honest register
// calls of record: indigo-education-group's '8021 x14' family read was tuition
// marketing (0 binds); no-waffle-gcse's '0475 x31' family read was UK GCSE lit
// (1 bind: Ozymandias, on BOTH the AQA cluster and the CIE list; the 'Singh
// Song' suffix collision against Szirtes' 'Song' rejected per the disclosed P18
// amendment); really-academics/chemistry-that-counts unit-summary titles bind
// only where tokens are distinctive at the df<=3 bar (the P17 team-elevare
// precedent); watchme-do-math's vlog remainder and examcrack's 9709 maths
// walkthroughs skip honestly (section 6). 28 courses append here BEFORE the P4
// inherit loop; the 13 P4 inherit CHILDREN with direct P18 rows
// (scripts/p18/p18-courses.json is the committed partition of record) append
// AFTER the loop in P18B below (the P11B/P13B/P14B/P15B/P17B shape).
const P18 = [
  "cie-a-level-biology-25",
  "cie-a-level-business-23",
  "cie-a-level-chemistry-25",
  "cie-a-level-economics-23",
  "cie-a-level-physics-25",
  "cie-as-business-23",
  "cie-igcse-accounting-21",
  "cie-igcse-accounting-25",
  "cie-igcse-biology-23",
  "cie-igcse-chemistry-23",
  "cie-igcse-economics-20",
  "cie-igcse-economics-25",
  "cie-igcse-english-literature-21",
  "cie-igcse-environmental-management-25",
  "cie-igcse-further-maths-additional-maths-25",
  "cie-igcse-geography-20",
  "cie-igcse-geography-25",
  "cie-igcse-ict-21",
  "cie-igcse-maths-25-extended",
  "cie-igcse-physics-23",
  "igcse-biology-19",
  "igcse-business-19",
  "igcse-chemistry-19",
  "igcse-further-maths-19",
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
  "igcse-maths-b-16",
  "igcse-physics-19",
];
const P18_LANE_NAME = "external-channels-p18 (p18-residual-gap judgment lane: the fresh post-P17 residual sweep \u2014 4PM0/4PM1 Further Pure, 8021 General Paper, CIE A-level sciences 9700/9701/9702 paper routing, 0580 paper routing with the generalized spine-code precedence over O-Level duals, the International-GCSE-ICT register text, the P16 Class W predicate with the disclosed P18 suffix-collision ledger; honest register calls: indigo 8021 = tuition marketing 0 binds, no-waffle 0475 = UK GCSE lit with 1 genuine dual-anthology bind, the unit-summary pools bind only at the df<=3 bar)";
for (const course of P18) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p18.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p18.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p18 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  if (!existsSync(contentPath))
    throw new Error(`${course}: p18 targets only existing covered courses — content file missing`);
  const content = JSON.parse(readFileSync(contentPath, "utf8"));
  if (!content.review) errors.push(`${course}: existing content file has no review block`);
  if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
  if (errors.length) break;

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p18 rows — drop prior rows by video id and the prior p18 lane entry before
  // re-appending, so a re-emit from post-p18 state is a no-op. The lane-name
  // token 'p18-residual-gap judgment lane' is DISTINCT from the P17 lane name
  // so the two phases' lane filters never strip each other's entries.
  const p18Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p18Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p18-residual-gap judgment lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p18 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p18 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p18 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p18 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p18 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p18 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p18 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p18 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p18 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p18 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p18 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p18 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP18 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP18.has(k)) errors.push(`${course}: duplicate p18 row across union ${k}`);
    haveKeysP18.add(k);
  }
  const haveVidsP18 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP18.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p18 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p18 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP18 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP18 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP18.size,
    specPointsUnmapped: specByCode.size - allSpecsP18.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP18.size,
    videosUnmapped: content.videos.length - mappedVidsP18.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p18Lane = {
    lane: P18_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p18Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p18 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p18 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p18.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP18 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP18.includes("p18-residual-gap") ? baseLaneP18 : baseLaneP18 + " + p18-residual-gap",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p18 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, pre-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P19 gap-profile judgment lane =====
// The P19 gap-profile sweep (scripts/p19/gap_profile_p19.json: 2,932 unmapped of
// 10,814 spec points across 86 courses at hub main 1c83ba48 — the CURRENT residual
// after P18) swept 28 clusters / 84 NEW-angle queries -> 389 channels, identity gate
// 43/43, register gate 25 filed (17 T1 + 8 T2) + 18 honest drops; inventories x25 =
// 7,098 uploads with the overlap law ALL PASS (0 vs the hub shipped union 14,288,
// 0 vs prior lane inventories 59,134 AND 0 intra-P19; filing PR #364) -> owner
// "run P19 judgment" admits the pools and opens the judgment gate. Routing: the
// P15/P17/P18 gate ladder + the P16 Class W predicate with the P17/P18 amendments
// plus the P19 additions of record: 0607 International Maths (the NEW register),
// 0450 business (+ the disclosed 7115 dual), the topic-number register (igbiocomplete
// "(topic N.M.K)" exact-point binds + the co-ordinated P/B/C-prefixed twin where the
// 2025-2027 co-ord spine carries the same number — the shared-0625-structure law;
// the combined-23 numbering diverges and is NOT bound), the study-buddy leading/pipe
// "N. {Topic}" register with stem token-agreement, the 0654 section-scoped B/P/C
// register (sciencewithchun), the chapter-scoped 0417 register (tatchen), the
// "IGCSE (9-1) Maths B" infix form, the "O level/ IGCSE Accounting" form, the
// "Cambridge AS/A2 Economics" form, the "AS/A Level Business" unit-series forms
// (pool-scoped), and the spaced "WPH 16" IAL form. P19 disclosed amendments: the
// tokenizer stems to singular (consistent on both sides of the df tables);
// split_fields gains the dash-run separator. Honest register calls of record:
// ginger-mathematician's gate '4MA1 x159' family read re-adjudicated to CIE
// 0580/0607/0606 per the channel's Cambridge branding (the 4MA1 deficits stay open,
// re-sweepable); benzakademi's '8291 x13' was the Anna-university GE8291 EVS register
// (0 binds, the P17 nevdoes/indigo precedent); academic-plus's 'A-Level Business'
// family was board-agnostic (only explicit 9609/4BS1 titles bind).
// The 19 direct courses emit here (pre-inherit); the 9 P4 inherit CHILDREN with
// direct P19 rows (scripts/p19/p19-courses.json is the committed partition of record)
// append AFTER the loop in P19B below (the P11B/P13B/P14B/P15B/P17B/P18B shape).
const P19 = [
  "cie-a-level-business-23",
  "cie-a-level-economics-23",
  "cie-as-business-23",
  "cie-igcse-accounting-21",
  "cie-igcse-accounting-25",
  "cie-igcse-biology-23",
  "cie-igcse-business-25",
  "cie-igcse-chemistry-23",
  "cie-igcse-economics-20",
  "cie-igcse-economics-25",
  "cie-igcse-environmental-management-25",
  "cie-igcse-further-maths-additional-maths-25",
  "cie-igcse-ict-21",
  "cie-igcse-maths-25-extended",
  "cie-igcse-physics-23",
  "igcse-biology-19",
  "igcse-business-19",
  "igcse-ict-17",
  "igcse-maths-b-16"
];
const P19_LANE_NAME = "external-channels-p19 (p19-gap-profile judgment lane: the fresh post-P18 residual sweep — 0607 International Maths and 0450 business (the NEW P19 registers), the topic-number/0654-section/chapter-scoped registers, the shared-0625-structure co-ordinated twin binds, 0606/0580/0452/0455/0417/0625/0620/0610/9708/9609/4BS1/4MB1/4MA1 paper routing, the spaced WPH form, the P16 Class W predicate with the P17/P18 amendments; honest register calls: ginger 4MA1 = CIE 0580 re-adjudication, benzakademi 8291 = Anna-university GE8291 0 binds, academic-plus bare A-Level Business = board-agnostic)";
for (const course of P19) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p19.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p19.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p19 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p19 targets only existing covered courses — content file missing`);

  // p19 rows — drop prior rows by video id and the prior p19 lane entry before
  // re-appending, so a re-emit from post-p19 state is a no-op. The lane-name
  // token 'p19-gap-profile judgment lane' is DISTINCT from the P18 lane name
  // ('p18-residual-gap judgment lane').
  const p19Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p19Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p19-gap-profile judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p19 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p19 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p19 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p19 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p19 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p19 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p19 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p19 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p19 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p19 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p19 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p19 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP19 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP19.has(k)) errors.push(`${course}: duplicate p19 row across union ${k}`);
    haveKeysP19.add(k);
  }
  const haveVidsP19 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP19.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p19 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p19 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP19 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP19 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP19.size,
    specPointsUnmapped: specByCode.size - allSpecsP19.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP19.size,
    videosUnmapped: content.videos.length - mappedVidsP19.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p19Lane = {
    lane: P19_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p19Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p19 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p19 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p19.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP19 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP19.includes("p19-gap-profile") ? baseLaneP19 : baseLaneP19 + " + p19-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p19 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, pre-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P20 gap-profile judgment lane =====
// The P20 gap-profile sweep (scripts/p20/gap_profile_p20.json: 2,660 unmapped of
// 10,814 at hub 1389bf21 incl. the P19 emit) -> 35 admitted pools (10,611 uploads,
// 0 overlap vs the shipped union AND all prior lane inventories AND 0 intra-P20;
// filing PR #366) -> owner "run P20 judgment" admits the pools and opens the
// judgment gate. Routing: the P15-P19 gate ladder plus the P20 registers of
// record (see the lane name below). The P20-children with direct rows append
// AFTER the inherit cascade in P20B below (the P11B/.../P19B shape).
// The P20 gap-profile sweep (scripts/p19/gap_profile_p19.json: 2,932 unmapped of
// 10,814 spec points across 86 courses at hub main 1c83ba48 — the CURRENT residual
// after P18) swept 28 clusters / 84 NEW-angle queries -> 389 channels, identity gate
// 43/43, register gate 25 filed (17 T1 + 8 T2) + 18 honest drops; inventories x25 =
// 7,098 uploads with the overlap law ALL PASS (0 vs the hub shipped union 14,288,
// 0 vs prior lane inventories 59,134 AND 0 intra-P20; filing PR #364) -> owner
// "run P20 judgment" admits the pools and opens the judgment gate. Routing: the
// P15/P17/P18 gate ladder + the P16 Class W predicate with the P17/P18 amendments
// plus the P20 additions of record: 0607 International Maths (the NEW register),
// 0450 business (+ the disclosed 7115 dual), the topic-number register (igbiocomplete
// "(topic N.M.K)" exact-point binds + the co-ordinated P/B/C-prefixed twin where the
// 2025-2027 co-ord spine carries the same number — the shared-0625-structure law;
// the combined-23 numbering diverges and is NOT bound), the study-buddy leading/pipe
// "N. {Topic}" register with stem token-agreement, the 0654 section-scoped B/P/C
// register (sciencewithchun), the chapter-scoped 0417 register (tatchen), the
// "IGCSE (9-1) Maths B" infix form, the "O level/ IGCSE Accounting" form, the
// "Cambridge AS/A2 Economics" form, the "AS/A Level Business" unit-series forms
// (pool-scoped), and the spaced "WPH 16" IAL form. P20 disclosed amendments: the
// tokenizer stems to singular (consistent on both sides of the df tables);
// split_fields gains the dash-run separator. Honest register calls of record:
// ginger-mathematician's gate '4MA1 x159' family read re-adjudicated to CIE
// 0580/0607/0606 per the channel's Cambridge branding (the 4MA1 deficits stay open,
// re-sweepable); benzakademi's '8291 x13' was the Anna-university GE8291 EVS register
// (0 binds, the P17 nevdoes/indigo precedent); academic-plus's 'A-Level Business'
// family was board-agnostic (only explicit 9609/4BS1 titles bind).
// The 19 direct courses emit here (pre-inherit); the 9 P4 inherit CHILDREN with
// direct P20 rows (scripts/p20/p20-courses.json is the committed partition of record)
// append AFTER the loop in P20B below (the P11B/P13B/P14B/P15B/P17B/P18B shape).
const P20 = [
  "cie-a-level-accounting-21",
  "cie-a-level-biology-25",
  "cie-a-level-business-23",
  "cie-a-level-chemistry-25",
  "cie-a-level-computer-science-19",
  "cie-a-level-economics-23",
  "cie-a-level-maths-20-mechanics",
  "cie-a-level-maths-20-probability-and-statistics-1",
  "cie-a-level-maths-20-probability-and-statistics-2",
  "cie-a-level-maths-20-pure-1",
  "cie-a-level-maths-20-pure-2",
  "cie-a-level-maths-20-pure-3",
  "cie-a-level-physics-25",
  "cie-as-accounting-21",
  "cie-as-business-23",
  "cie-as-maths-20-mechanics",
  "cie-as-maths-20-pure-1",
  "cie-as-maths-20-pure-2",
  "cie-igcse-accounting-21",
  "cie-igcse-accounting-25",
  "cie-igcse-biology-23",
  "cie-igcse-business-25",
  "cie-igcse-chemistry-23",
  "cie-igcse-computer-science-23",
  "cie-igcse-economics-20",
  "cie-igcse-english-literature-21",
  "cie-igcse-environmental-management-25",
  "cie-igcse-further-maths-additional-maths-25",
  "cie-igcse-geography-20",
  "cie-igcse-geography-25",
  "cie-igcse-ict-21",
  "cie-igcse-maths-25-extended",
  "cie-igcse-physics-23",
  "igcse-chemistry-19",
  "igcse-ict-17",
  "igcse-physics-19",
];
const P20_LANE_NAME = "external-channels-p20 (p20-gap-profile judgment lane: the fresh post-P19 residual sweep — the 9700/9701/9702 CIE A-level sciences paper-number registers, the 9706 accounting paper-level law with the specimen/question class, the 9709 component routing of record (P1/P2/P3/M1/S1/S2 — bare component-less walkthroughs still skip per ANCHOR-GRANULARITY section 6), 9618/0478 CS, the combined-0653 shared-paper law, the 0460 dual-face law, the WCH/WPH unit-question + spaced-NN classes, the modular-science Unit-N-over-code law, the biochemlogy label-agreement law of record (channels renumber by playlist index — the marker/label gate), the topic-overclaim re-adjudication gate, the numbered-lesson-series concept law, the subtopic-scoped lecture gate; honest register calls: mathlete 4MA1 = the 0580 re-adjudication (the 4MA1 deficits stay open), hendrik IBDP + walter 9231 = no spine course 0 binds, the-lightup-hub lit = 1 Class W bind with the AQA-branded remainder skipped)";
for (const course of P20) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p20.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p20.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p20 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p19 targets only existing covered courses — content file missing`);

  // p19 rows — drop prior rows by video id and the prior p20 lane entry before
  // re-appending, so a re-emit from post-p19 state is a no-op. The lane-name
  // token 'p20-gap-profile judgment lane' is DISTINCT from the P18 lane name
  // ('p18-residual-gap judgment lane').
  const p20Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p20Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p20-gap-profile judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p20 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p20 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p19 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p19 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p19 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p19 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p19 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p19 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p19 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p19 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p20 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p19 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP20 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP20.has(k)) errors.push(`${course}: duplicate p20 row across union ${k}`);
    haveKeysP20.add(k);
  }
  const haveVidsP20 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP20.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p20 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p20 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP20 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP20 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP20.size,
    specPointsUnmapped: specByCode.size - allSpecsP20.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP20.size,
    videosUnmapped: content.videos.length - mappedVidsP20.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p20Lane = {
    lane: P20_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p20Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p20 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p20 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p20.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP20 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP20.includes("p20-gap-profile") ? baseLaneP20 : baseLaneP20 + " + p20-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p20 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, pre-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P21 residual-wave judgment lane =====
// The P21 residual wave (owner-scoped: 4GE1 + IAL sciences, owner order
// "proceed with the next residual wave (P21) targeting the geography-19 and
// IAL-science gap" 2026-11-28) — the 9 filed pools of the filing PR #369 were
// admitted by the wave order per the P15/P17/P18/P19/P20 convention, judgment
// PR #370. 4,225 pool uploads dispositioned exactly-once; 1,048 owner-reviewed
// rows onto 6 courses (523 Tier B anchors + 525 spec rows). Routing: the P15-P20
// gate ladder (the WCH/WPH/WBI IAL unit + session/paper/question evidence class —
// the P14 Assil law + the P20 question-set amendment + the spaced-NN form with
// the P21 unit-mapping correction of record; the old-GCE papers under the P9
// IAL-cross-register law; the WBI unit-revision register; the distinctive-token
// ladder with the label-agreement + topic-overclaim gates; the CIE-IGCSE lesson
// register under the spine-code precedence over the O-Level duals; the
// multi-board dual-face binds, the fiifi law). The P21-children with direct rows
// (scripts/p21/p21-courses.json is the committed partition of record) append
// AFTER the inherit cascade in P21B below (the P11B/.../P20B shape).
const P21 = [
  "cie-a-level-biology-25",
  "cie-igcse-chemistry-23",
  "cie-igcse-physics-23",
];
const P21_LANE_NAME = "external-channels-p21 (p21-residual-wave judgment lane, owner-scoped: the fresh post-P20 residual sweep over the four named deficits 4GE1 183 / WCH 164 / WBI 106 / WPH 102 — the WCH/WPH content-question registers (zainul-arfeen-ial's IAL A2/AS Unit-N topicwise STRUCTURE-QUESTIONS classes + thinka's multi-board Edexcel/CIE/OxfordAQA lesson register with the IAL+9700 dual-face binds, the fiifi law; the OxfordAQA YBI11/YCH/YPH register has no video spine course, the books YCH11/YPH11 class) + the WPH paper-register pools (fpl-physics, naturalsciencesolution incl. the WPH04/05 old-code form, infinity-maths-pro, gorkem-cavli under the P14 ExamSolutions P9 IAL-cross-register law, physics-with-dibdabbs) + the WBI unit-revision register (n-ali) — the spaced-NN unit mapping carries the P21 correction of record (11-16 -> units 1-6 via n-10; 01-06 -> via n; 21-26 -> via n-20; the P19/P20 shipped labels disclosed NOT re-opened); igcse-geography-19 = 0 binds AS CALLED (no pool carries the 4GE1 register — the fourth dedicated sweep confirms the scarcity call of record); the CIE-IGCSE lesson register binds under the spine-code precedence over the O-Level duals (the P14 zainematics law))";
for (const course of P21) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p21.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p21.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p21 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p19 targets only existing covered courses — content file missing`);

  // p19 rows — drop prior rows by video id and the prior p20 lane entry before
  // re-appending, so a re-emit from post-p19 state is a no-op. The lane-name
  // token 'p21-residual-wave judgment lane' is DISTINCT from the P18 lane name
  // ('p18-residual-gap judgment lane').
  const p21Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p21Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p21-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p21 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p21 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p19 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p19 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p19 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p19 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p19 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p19 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p19 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p19 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p21 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p19 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP21 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP21.has(k)) errors.push(`${course}: duplicate p21 row across union ${k}`);
    haveKeysP21.add(k);
  }
  const haveVidsP21 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP21.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p21 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p21 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP21 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP21 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP21.size,
    specPointsUnmapped: specByCode.size - allSpecsP21.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP21.size,
    videosUnmapped: content.videos.length - mappedVidsP21.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p21Lane = {
    lane: P20_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p21Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p21 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p21 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p21.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP21 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP21.includes("p20-gap-profile") ? baseLaneP21 : baseLaneP21 + " + p20-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p21 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P22 residual-wave judgment lane =====
// The P22 residual wave (owner-scoped: the chemistry/ICT/maths registers, owner
// order "P22 on the chemistry/ICT/maths registers" 2026-11-30) — the 21 filed
// pools of the filing PR #372 were admitted by the wave order per the
// P15..P21 convention, judgment tranche (this PR). 6,002 pool uploads
// dispositioned exactly-once; 974 owner-reviewed rows onto 7 courses (772 Tier B
// anchors + 202 spec rows). Routing: the P15-P21 gate ladder (the 4IT1
// practical-paper/solved-paper register — the P20 question-set/specimen amendment
// + the P22 practical-task class; the 0417/0983 specimen-practical register under
// the P19 chapter-scoped law; the 4MA1 paper-question register + the 4MA0
// old-code form 3H/3HR/4H under the P9 successor law 4MA0 -> 4MA1; the WCH
// unit+session question anchors under the P14 Assil law + the P21 unit-mapping
// correction; the distinctive-token ladder with the label-agreement + topic-overclaim
// gates SHARPENED for the short-topic-name maths spines; the fiifi dual-face binds;
// the mixed-channel register law — untokened titles of mixed-register channels skip,
// the ginger re-adjudication precedent). The P22-children with direct rows
// (scripts/p22/p22-courses.json is the committed partition of record) append
// AFTER the inherit cascade in P22B below (the P11B/.../P21B shape).
const P22 = [
  "cie-a-level-chemistry-25",
  "cie-igcse-chemistry-23",
  "cie-igcse-ict-21",
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
];
const P22_LANE_NAME = "external-channels-p22 (p22-residual-wave judgment lane, owner-scoped: the fresh post-P21 residual sweep over the chemistry/ICT/maths registers WCH 141 / 4IT1 106 / 4MA1-H 100 / 4MA1-F 95 — the 4IT1 registers the P18-P21 sweeps never clustered (mr-ike-ict's practical-paper register x287, igcse-ict-cs-by-rebecca's dual-face lesson+practical register, edexcel-it-guru's chapter register p15-sentinel, thecodeq's solved-paper register p17-sentinel, the 0417 specimen-practical face), ahmad-karam-igcse-maths's 4MA1 paper-question register x226 + burdett/mr-flynn/hypatiamath/bjj walkthroughs + the 4MA0 old-code form under the P9 successor law, and chemistry-with-tahsan's Edexcel A2 content register riding the P9 IAL-cross-register law onto the WCH faces + the 0620/9701 CIE faces per the TARGETS convention — the topic-overclaim re-adjudication gate SHARPENED for the short-topic-name maths spines (a paper-question title naming a topic word is not a topic-complete lecture) + the mixed-channel register law (untokened titles of mixed-register channels skip, the ginger re-adjudication precedent); igcse-maths-a-modular-24-* stay inherit-fed (no P22 pool title carries the honest 4XM unit-paper form); igcse-geography-19 = 0 binds AS CALLED (no pool — the scarcity call of record))";
for (const course of P22) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p22.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p22.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p22 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p22 targets only existing covered courses — content file missing`);

  // p22 rows — drop prior rows by video id and the prior p22 lane entry before
  // re-appending, so a re-emit from post-p22 state is a no-op. The lane-name
  // token 'p22-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p22Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p22Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p22-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p22 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p22 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p22 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p22 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p22 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p22 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p22 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p22 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p22 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p22 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p22 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p22 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP22 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP22.has(k)) errors.push(`${course}: duplicate p22 row across union ${k}`);
    haveKeysP22.add(k);
  }
  const haveVidsP22 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP22.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p22 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p22 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP22 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP22 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP22.size,
    specPointsUnmapped: specByCode.size - allSpecsP22.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP22.size,
    videosUnmapped: content.videos.length - mappedVidsP22.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p22Lane = {
    lane: P22_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p22Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p22 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p22 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p22.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP22 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP22.includes("p22-residual-wave") ? baseLaneP22 : baseLaneP22 + " + p22-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p22 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P23 residual-wave judgment lane =====
// The P23 residual wave (owner-scoped: the english/humanities registers, owner
// order "Proceed" on the P23 proposal, 2026-12-02) — the 15 filed pools of the
// filing PR #374 PLUS the FIVE un-adjudicated P15-era inventory admissions
// (english-with-ms-irum / virtual-pathways / miss-cutu / mini-lessons-gp /
// ace-the-exam — machine-checked zero disposition records across p15..p22, the
// P16 RESERVED-adjudication precedent) were admitted by the wave order per the
// P15..P22 convention, judgment tranche (this PR). 19,480 pool uploads
// dispositioned exactly-once; 174 owner-reviewed rows onto 3 courses (16 Tier B
// 8021 session/paper anchors + 158 spec rows). Routing: the P16 Class W set-text
// law + the P17/P18 amendments with the P23 SURNAME author law (last-token
// equality) and the SHORT-WORK RE-ADJUDICATION GATE of record (binds of
// single-word/<10-char work names need an agreeing author or the CIE-lit
// register token — the first run's degenerate idiom/trivia rows corrected), the
// GP TOPIC >=2-informative-token containment bar (the degenerate single-token
// bar of the P11 lesson), the 8021 session/paper anchors (the P12 law + the P20
// worked-example amendment), the EM verbatim topic/section-name binding (the
// P13 law), the AICE Unit-N-over-code law (the P20 modular-science analog) and
// the distinctive-token ladder (df<=3). No P23B: none of the three targets is a
// P4 inherit child (the P16 shape — a pre-inherit-only lane).
const P23 = [
  "cie-as-english-general-paper-21",
  "cie-as-environmental-management-20",
  "cie-igcse-english-literature-21",
];
const P23_LANE_NAME = "external-channels-p23 (p23-residual-wave judgment lane, owner-scoped: the fresh post-P22 residual sweep over the english/humanities registers lit-21 96 / GP-21 70 / EM-20 64 — the lit-21 Class W set-text register (wetherby-senior-english's Vol 2 Part 4 list BY NAME — the school-department channel carrying the biggest lit-21 residual list —, jazmin-henareh's CIE IGCSE Literature register incl. the Stories of Ourselves face, mr-ellis-english's Songs of Ourselves REVISION register, aurora-realm-of-english-literature's Crumbs drama register — the first dedicated drama-list channel any sweep has caught, the multi-work explainer class of thecursed-culture, the prose set texts and the 2023-2025 drama lists), the GP TOPIC register verbatim (ace-the-exam — the fifth un-adjudicated admission of record, the P16 RESERVED-adjudication precedent) + the 8021 session/paper anchors (the P12 law + the P20 worked-example amendment), and the 8291 EM verbatim topic/section binding + the AICE Unit-N-over-code law (the P20 modular-science analog) — the P23 SURNAME author law (last-token equality; the plain 1-token intersection is NOT agreement) and the SHORT-WORK RE-ADJUDICATION GATE of record (binds of single-word/<10-char work names need an agreeing author or the CIE-lit register token — the first run's degenerate idiom/trivia rows corrected: 24 gated) + the GP >=2-informative-token containment bar (the degenerate single-token bar of the P11 lesson); the FIVE un-adjudicated P15-era inventory admissions (english-with-ms-irum 132 / virtual-pathways 349 / miss-cutu 51 / mini-lessons-gp 4 / ace-the-exam 2,500 — machine-checked zero disposition records across p15..p22) admitted per the P16 RESERVED-adjudication precedent; igcse-geography-19 = 0 binds AS CALLED (no pool — the scarcity call of record))";
for (const course of P23) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p23.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p23.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p23 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p23 targets only existing covered courses — content file missing`);

  // p23 rows — drop prior rows by video id and the prior p23 lane entry before
  // re-appending, so a re-emit from post-p23 state is a no-op. The lane-name
  // token 'p23-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p23Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p23Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p23-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p23 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p23 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p23 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p23 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p23 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p23 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p23 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p23 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p23 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p23 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p23 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p23 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP23 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP23.has(k)) errors.push(`${course}: duplicate p23 row across union ${k}`);
    haveKeysP23.add(k);
  }
  const haveVidsP23 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP23.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p23 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p23 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP23 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP23 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP23.size,
    specPointsUnmapped: specByCode.size - allSpecsP23.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP23.size,
    videosUnmapped: content.videos.length - mappedVidsP23.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p23Lane = {
    lane: P23_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p23Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p23 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p23 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p23.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP23 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP23.includes("p23-residual-wave") ? baseLaneP23 : baseLaneP23 + " + p23-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p23 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P24 residual-wave judgment lane =====
// The P24 residual wave (owner-scoped: the WBI/4MA1-H/4IT1 tier, owner order
// "Proceed with (a)", 2026-12-02) — the 23 filed pools of the filing PR #376
// (zero un-adjudicated admissions machine-checked — the P16 RESERVED lever
// stays unused) were admitted by the wave order per the P15..P23 convention,
// judgment tranche (this PR). 11,418 pool uploads dispositioned exactly-once;
// 95 owner-reviewed rows onto 3 courses (0 Tier B + 95 spec rows — the
// paper-question register law: the P22 4MA1-H lesson governs the wave design).
// Routing: the Edexcel-IAL CP numbered gate + the topic-lecture gate (route B
// the verbatim adjacent bigram + route T >=3 tokens with a df==1 defining
// token, unique-best over ALL spine points with bind-only-if-unmapped), the
// GENERIC-META blocklist, the conic/off-subject and cross-subject guards, the
// unit-review route restricted to the review register. No P24B: none of the
// three targets is a P4 inherit child (the P16 shape — a pre-inherit-only lane).
const P24 = [
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
];
const P24_LANE_NAME = "external-channels-p24 (p24-residual-wave judgment lane, owner-scoped: the fresh post-P23 residual sweep over the next tier WBI 103 / 4MA1-H 99 / 4IT1 93 — the Edexcel-IAL biology core-practical numbered register (lisa-the-science-tutor's CP1..CP18 series, the machine-checkable CP gate) + the topic-explainer register (bacterial growth curves, saltatory conduction, synapses, antigens/antibodies, speciation, GPP, the Calvin cycle, brain scans, auxin/phytochrome, cystic fibrosis, biodiversity/endemism, trophic transfers), the multi-board A-level biology register naming Edexcel (launchpad-learning, the fiifi dual-side law) and the practicals register (biology-practicals-and-revision: quadrats/transects, plant-pigment chromatography, respiration in yeast); the 4MA1-H topic-lecture register at the exact crossover points (the P22 lesson of record applied at sweep design: paper-question registers are anchors, not spec binds — this wave swept the TOPIC LECTURE supply; the y=mx+c slope-intercept family via 'intercept' the df1 defining token, the probability family, vectors, IQR, metric units, algebraic sets, subject-of-formula, mixed numbers, terminating decimals; the US-terminology remainder binds only where the tokens agree); the Edexcel-IGCSE-ICT theory register (LAN types, SSD vs HDD, WAP vs router, WiFi security, bitmap/vector — the chapter register carries NO chapter-over-code route, no chapter->spec map of record) — the P24 JUDGMENT LAWS of record (the three-run audit trail, the P23 short-work-gate precedent): the DEFINING-TOKEN rule (>=1 agreeing token at df==1), the ALL-POINTS BEST-MATCH rule (unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the GENERIC-META blocklist + the structural-STOP additions, route B the verbatim adjacent bigram + route T >=3 tokens with a df1 defining token, the conic class skips, the cross-subject bio-context guard for the chemistry-branded pools, the unit-review route restricted to the review register per the P22 topic-overclaim gate; Tier B = 0 of record (the paper-question register law); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused — the only zero-record sweep hit science-with-hazel is the P14 pool of record))";
for (const course of P24) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p24.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p24.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p24 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p24 targets only existing covered courses — content file missing`);

  // p24 rows — drop prior rows by video id and the prior p24 lane entry before
  // re-appending, so a re-emit from post-p24 state is a no-op. The lane-name
  // token 'p24-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p24Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p24Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p24-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p24 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p24 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p24 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p24 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p24 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p24 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p24 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p24 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p24 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p24 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p24 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p24 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP24 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP24.has(k)) errors.push(`${course}: duplicate p24 row across union ${k}`);
    haveKeysP24.add(k);
  }
  const haveVidsP24 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP24.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p24 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p24 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP24 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP24 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP24.size,
    specPointsUnmapped: specByCode.size - allSpecsP24.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP24.size,
    videosUnmapped: content.videos.length - mappedVidsP24.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p24Lane = {
    lane: P24_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p24Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p24 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p24 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p24.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP24 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP24.includes("p24-residual-wave") ? baseLaneP24 : baseLaneP24 + " + p24-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p24 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P25 residual-wave judgment lane =====
// The P25 residual wave (owner-scoped: the 4GE1/WCH tier, owner order
// "Proceed with Next lane", 2026-12-11) — the 26 filed pools of the filing PR
// #381 (zero un-adjudicated admissions machine-checked — the P16 RESERVED lever
// stays unused) were admitted by the wave order per the P15..P24 convention,
// judgment tranche. 7,818 pool uploads dispositioned exactly-once; 80
// owner-reviewed rows onto 2 courses (0 Tier B + 80 spec rows — the
// paper-question register law: the P22 4MA1-H lesson governs the wave design).
// Routing: the WCH machine-checkable CP gate with the content-consistency
// requirement + the spec-code register + the topic-lecture gate (route B
// the verbatim adjacent bigram + route T >=3 tokens with a df==1 defining
// token, unique-best over ALL spine points with bind-only-if-unmapped), the
// GENERIC-META blocklist + the modifier/condition additions, the subject-name
// STOP additions, the POINT-FRAME GUARDS (WCH 2.4; 4GE1 S2.175), NO
// topic-over-code route of record for WCH (the 4CH1-numbering collision class
// — the spine-code precedence law), the CIE-face skip, the chem/geo context
// guards. The P25B partition is the committed design: ial-chemistry-17 rides
// the P25B append-after-inherit section (the P4-inherit child of
// cie-a-level-chemistry-25 — the P21B/P22B/P24B shape), igcse-geography-19
// rides THIS direct section (pre-inherit).
const P25 = [
  "igcse-geography-19",
];
const P25_LANE_NAME = "external-channels-p25 (p25-residual-wave judgment lane, owner-scoped: the fresh post-P24 residual sweep over the next tier 4GE1 183 / WCH 141 — the geography queries at the DEFICIT-POINT granularity the five prior geography sweeps never ran (the 47 prior strings were paper/revision/case-study/unit-topic level) and the chemistry queries at the DEFICIT-POINT granularity incl. the SIX specific unmapped CORE PRACTICALS the six prior chemistry sweeps never ran (CP1 molar volume, CP3 HCl concentration, CP5 halogenoalkane hydrolysis rates, CP6 2-methylpropan-2-ol chlorination, CP7 propan-1-ol oxidation, CP15 unknowns analysis) — the 111-query all-new sweep (0 collisions vs the NINE caches, 482 prior strings; 489 distinct channels = 385 truly new + 104 known-deduped) + the identity gate 26/26 + the enumeration 7,818 uploads + the register gate 26 filed (13 T1 + 13 T2 thin/sentinel-disclosed) + 23 sweep-level honest drops of record (the AP/UPSC/Grade-12-SA/HSC/kids/wide-explainer NT classes, densities recorded) + 10 sentinel re-proposals WITH disclosure (the-chemistry-tutor p18/51, chemistry-student p19/37, chemistry-with-ir p15/14, allery-chemistry p15/13+P2F lineage, hrb-education p17/13, science-shorts p15/7, viking-geo p15/7 — the FIRST 4GE1 on-register pool any sweep has caught, royal-society-of-chemistry p20/6, tailored-tutors p22/5, toby-dunkin p17/5); the P25 JUDGMENT LAWS of record (the three-run audit trail, the P24-committed bar applied verbatim): the WCH CP gate with the CONTENT-CONSISTENCY requirement (the CP self-numbering-conflict class dies), the SPEC-CODE gate (the explicit point code + topic-token agreement, prefix-safe), the DEFINING-TOKEN rule (>=1 agreeing token at df==1), the ALL-POINTS BEST-MATCH rule (unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the GENERIC-META blocklist + the P25 modifier/condition additions (large/scale/small, cold/hot/dilute/concentrated/aqueous) and the subject-name STOP additions (chemistry/chemical/geography/across/red), route B the verbatim adjacent bigram + route T >=3 tokens with a df1 defining token, the POINT-FRAME GUARDS (the WCH 2.4 number-determination frame; the 4GE1 S2.175 coastal frame vs the river-management class), NO topic-over-code route of record for WCH (the 4CH1-numbering collision class — the spine-code precedence law), the CIE-face skip (9701/0620/Cambridge) unless an Edexcel token rides (the fiifi dual law), the cross-subject chem/geo context guards, the 41 allery shipped ids skipping as duplicate coverage (the P2F pool of record lineage, machine-checked 41/41 inside the p2f TSV); the S9 transferable-skills meta points carry the STRUCTURAL 0-bind call of record (30 points with <=2 content tokens — no video supply as topic lectures, disclosed); Tier B = 0 of record (the paper-question register law); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";
for (const course of P25) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p25.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p25.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p25 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p25 targets only existing covered courses — content file missing`);

  // p25 rows — drop prior rows by video id and the prior p25 lane entry before
  // re-appending, so a re-emit from post-p25 state is a no-op. The lane-name
  // token 'p25-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p25Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p25Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p25-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p25 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p25 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p25 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p25 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p25 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p25 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p25 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p25 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p25 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p25 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p25 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p25 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP25 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP25.has(k)) errors.push(`${course}: duplicate p25 row across union ${k}`);
    haveKeysP25.add(k);
  }
  const haveVidsP25 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP25.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p25 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p25 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP25 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP25 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP25.size,
    specPointsUnmapped: specByCode.size - allSpecsP25.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP25.size,
    videosUnmapped: content.videos.length - mappedVidsP25.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p25Lane = {
    lane: P25_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p25Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p25 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p25 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p25.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP25 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP25.includes("p25-residual-wave") ? baseLaneP25 : baseLaneP25 + " + p25-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p25 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P26 residual-wave judgment lane =====
// The P26 second-pass residual wave (owner-scoped: the 4GE1/WCH deficits the
// P25 deficit-point angle unlocked, owner order "Proceed", 2026-12-12) — the 36
// filed pools of the filing PR #384 (zero un-adjudicated admissions
// machine-checked — the P16 RESERVED lever stays unused) were admitted by the
// wave order per the P15..P25 convention, judgment tranche. 15,523 pool
// uploads dispositioned exactly-once; 153 owner-reviewed rows onto 2 courses
// (0 Tier B + 153 spec rows — the paper-question register law: the P22 4MA1-H
// lesson governs the wave design). Routing: the 4GE1 NAMED-CASE-STUDY gate
// (the machine-checkable route table — the six case-study points + the S3.181
// impacts register; the register-gates-before-board-skips ordering refinement)
// + the WCH DEMONSTRATION gate (the route table — the P25 CP-gate analog
// extended to the demo/experiment/technique supply class) + the spec-code gate
// pass 2 + the chemworks RE-ADJUDICATION of record + the topic-lecture gate
// (route B the verbatim adjacent bigram + route T >=3 tokens with a df==1
// defining token, unique-best over ALL spine points with bind-only-if-unmapped),
// the ENVELOPE TIE-BREAK, the GENERIC-META blocklist + the subject-name STOP
// additions, the POINT-FRAME GUARDS (the run-2/run-3 corrections of record),
// NO topic-over-code route of record for WCH (the spine-code precedence law),
// the CIE-face skip, the chem/geo context guards, the oEmbed-liveness gate.
// The P26B partition is the committed design: ial-chemistry-17 rides the P26B
// append-after-inherit section (the P4-inherit child of
// cie-a-level-chemistry-25 — the P21B/P22B/P24B/P25B shape),
// igcse-geography-19 rides THIS direct section (pre-inherit).
const P26 = [
  "igcse-geography-19",
];
const P26_LANE_NAME = "external-channels-p26 (p26-residual-wave judgment lane, owner-scoped: the SECOND PASS on the two deficits the P25 deficit-point angle unlocked — 4GE1 171 left, the case-study/fieldwork-envelope register; WCH 112 left, the practical-demonstration supply class + the spec-code pass 2 — the 62-query all-new sweep (0 collisions vs the TEN caches, 593 prior strings; 489 distinct channels = 356 truly new + 133 known-deduped) + the identity gate 36/36 + the enumeration 15,523 uploads + the register gate 36 filed (13 T1 + 23 T2 thin/sentinel-disclosed) + 25 sweep-level honest drops of record (the FSc/FBISE/NSC/UPSC/Indian-e-content NT classes, the documentary/news/vlog/preview classes, the wide-explainer class, the density-call 2-hit duplicates — densities recorded) + 9 sentinel re-proposals WITH disclosure (geography-case-studies p15/13 — the literal named-case register, tutor2u p18/15, keducate p17/10, mr-b p17/6, geographer-online p19/5, wgsg-geography p25/3, mr-gedge p25/10 — the population-pyramid PRODUCTION face, the-student-shed p25/5 — BGCSE-face skills, rugby-school-chemistry p25/4 — the demo register; Cognito NOT re-proposable — the P2 site pool of record; Freesciencelessons the legacy-title exclusion); the P26 JUDGMENT LAWS of record (the FOUR-run audit trail, the P24/P25-committed bar applied verbatim): the 4GE1 NAMED-CASE-STUDY gate (the literal case-study shape or a canonical named-case token + the point DOMAIN-class token at content-consistency; the impacts/management discriminator splitting S3.181/S3.182; the register-gates-before-board-skips ordering refinement — the exam branding does not change what the lesson is), the WCH DEMONSTRATION gate (the route table — 2+ route matches = ambiguous skip; the run-2 corrections: the element-token-must-not-be-part-of-a-compound rule, the potassium-METAL+halogen face to the 8.13 register, the bare-metal oxidation-number token dies, the flameless-ration class dies), the WCH spec-code gate pass 2 + the chemworks RE-ADJUDICATION of record, the DEFINING-TOKEN rule (>=1 agreeing token at df==1), the ALL-POINTS BEST-MATCH rule (unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the ENVELOPE TIE-BREAK (the duplicated S3/S6 skill families resolve ONLY on the topic-frame token), the GENERIC-META blocklist + the subject-name STOP additions, the POINT-FRAME GUARDS (the run-2/run-3 corrections: the WCH 12.9 feasibility frame vs the conservation-of-mass class, the 4GE1 S8.226 institutions frame vs the monetary-policy face, the 4GE1 S7.224 responses frame vs the climate-evidence faces, the scheme-token/coastal-energy/agriculture-frame/high-pressure-formation case-route classes), NO topic-over-code route of record for WCH (the spine-code precedence law), the CIE-face skip unless an Edexcel token rides (the fiifi dual law), the cross-subject chem/geo context guards (extended with the demo-register and skills-register tokens), the oEmbed-liveness gate (the P19 null-payload law — the dead chemworks 1.4 face does not route, disclosed); the S9 transferable-skills meta points KEEP the P25 structural 0-bind call (30 points disclosed); Tier B = 0 of record (the paper-question register law); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";
for (const course of P26) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p26.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p26.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p26 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p26 targets only existing covered courses — content file missing`);

  // p26 rows — drop prior rows by video id and the prior p26 lane entry before
  // re-appending, so a re-emit from post-p26 state is a no-op. The lane-name
  // token 'p26-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p26Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p26Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p26-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p26 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p26 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p26 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p26 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p26 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p26 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p26 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p26 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p26 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p26 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p26 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p26 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP26 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP26.has(k)) errors.push(`${course}: duplicate p26 row across union ${k}`);
    haveKeysP26.add(k);
  }
  const haveVidsP26 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP26.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p26 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p26 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP26 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP26 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP26.size,
    specPointsUnmapped: specByCode.size - allSpecsP26.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP26.size,
    videosUnmapped: content.videos.length - mappedVidsP26.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p26Lane = {
    lane: P26_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p26Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p26 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p26 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p26.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP26 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP26.includes("p26-residual-wave") ? baseLaneP26 : baseLaneP26 + " + p26-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p26 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P27 residual-wave judgment lane =====
// The P27 residual wave (owner-scoped: the honest-ladder tier of record — the
// P26 closeout's named next-lane candidates 4MA1-F 86 / 4MA1-H 83 / 4IT1 87 —
// 256 of the 1,890 residual points, 13.5%, owner order "Proceed", 2026-12-12) —
// the 35 filed pools of the filing PR #387 (zero un-adjudicated admissions
// machine-checked — the P16 RESERVED lever stays unused) were admitted by the
// wave order per the P15..P26 convention, judgment tranche. 38,776 pool
// uploads dispositioned exactly-once; 316 owner-reviewed rows onto 3 courses
// (0 Tier B + 316 spec rows — the paper-question register law: the P22 4MA1-H
// lesson governs the wave design). Routing: the TOPIC-LECTURE gate at the
// committed P24 bar (route B the verbatim adjacent bigram + route T >=3 tokens
// with a df==1 defining token, unique-best over ALL spine points with
// bind-only-if-unmapped) PLUS the two P27 MAPS OF RECORD — (1) the TERMINOLOGY
// MAP of record (term_map.json — phrase-level US->UK title normalisation
// slope->gradient / scientific notation->standard form / factoring->factorising
// / center->centre; the df1 law UNCHANGED — the map only makes tokens
// agreeable); (2) the TRANSFORMATION-ROUTE TABLE of record (the 5.2 family
// section map — fires only when the standard gate found nothing AND a type
// token is present AND no graph-frame token; candidates = the type family; the
// bind needs >=1 qualifier token and the strict unique-best; ties skip; bound
// codes skip as duplicate coverage) — the P24 honest-skip class "re-adjudicable
// only with a terminology/section map of record" gets its named artifact. The
// THREE-RUN audit trail corrections of record: the bare-rotate TYPE_STEMS gap,
// the matrix/3D/measures frame guards on the 5.2 family, the F function-algebra
// df1-flood plot-frame guard (the P25 subject-name law analog), the F
// no-calculus frame + the H calculus-frame polysemy guard on
// 2.8B/2.2A/2.2E/3.3G, the integral/finance-settlement RE_CALC extensions, the
// GENERIC-META blocklist + the structural STOP, the paper-question register
// law, the P27 SA-grades NT class (grade 9..12 with no UK token), the oEmbed
// handle-resolution identity law. The P27B partition is the committed design:
// igcse-maths-a-18-foundation rides the P27B append-after-inherit section
// (the P4-inherit child of igcse-maths-a-18-higher specMap 110 — the
// P21B/P22B/P24B/P25B/P26B shape); igcse-ict-17 + igcse-maths-a-18-higher ride
// THIS direct section (pre-inherit).
const P27 = [
  "igcse-ict-17",
  "igcse-maths-a-18-higher",
];
const P27_LANE_NAME = "external-channels-p27 (p27-residual-wave judgment lane, owner-scoped: the honest-ladder tier of record — the P26 closeout's named next-lane candidates: 4MA1-F 86 left (NEVER directly swept; only the P24 4MA1-H inherit cascade touched it), 4MA1-H 83 left, 4IT1 87 left — 256 of the 1,890 residual points, 13.5% — the 65-query all-new sweep (0 collisions vs the ELEVEN caches, 655 unique prior strings; 390 distinct channels = 300 truly new + 90 known/sentinel) + the identity gate 35/35 + the enumeration 38,776 uploads + the register gate 35 filed (15 T1 + 20 T2 thin/micro/sentinel-disclosed) + 0 enumeration drops of record + 10 sentinel re-proposals WITH disclosure per the P22 Burdett promotion law (1st Class Maths x69 / GCSE Maths Tutor x42 / corbettmaths x38 / Maths Genie x19 / Mario's x13 / Khan x8 / Addvance x8 / Maths Prof x8 / Minity x7 / Brainstorm x7 deficit-point hits — the corrected-density evidence the P22 record names; the corbettmaths P18 drop was vs the 0607 international target, the P27 targets ARE UK 4MA1; Cognito NOT re-proposable — the P2 site pool of record; mathantics/Math-with-Mr-J/Organic-Chemistry-Tutor already-inventoried P24 pools, dedupe at judgment); the P27 JUDGMENT LAWS of record (the THREE-RUN audit trail, the P24/P25/P26-committed bar applied verbatim): the TOPIC-LECTURE gate (route B the verbatim adjacent bigram, both tokens df<=2 with >=1 at df==1; route T >=3 agreeing tokens with >=1 defining df==1 token; unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the TERMINOLOGY MAP of record (term_map.json — the US->UK phrase-level title normalisation; the df1 law unchanged), the TRANSFORMATION-ROUTE TABLE of record (the 5.2 family section map — the qualifier law + the strict unique-best inside the family + the graph-frame guard; the P24 honest-skip class 're-adjudicable only with a terminology/section map of record' gets its named artifact), the DEFINING-TOKEN rule, the ALL-POINTS BEST-MATCH rule, the GENERIC-META blocklist + the structural STOP, the THREE-RUN audit corrections (the bare-rotate TYPE_STEMS gap, the matrix/3D/measures 5.2 frame guards, the F function-algebra df1-flood plot-frame guard, the F no-calculus frame, the H calculus-frame polysemy on 2.8B/2.2A/2.2E/3.3G, the integral/finance-settlement RE_CALC extensions), the paper-question register law (Tier B = 0 of record), the P27 SA-grades NT class (grade 9..12 with no UK token), the oEmbed handle-resolution identity law (309 handle-form author_url rows resolved via the page-identity gate, 0 unresolved), the thumbnail-liveness fallbacks disclosed (7 — the P19..P26 null-payload precedent); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";
for (const course of P27) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p27.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p27.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p27 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p27 targets only existing covered courses — content file missing`);

  // p27 rows — drop prior rows by video id and the prior p27 lane entry before
  // re-appending, so a re-emit from post-p27 state is a no-op. The lane-name
  // token 'p27-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p27Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p27Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p27-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p27 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p27 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p27 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p27 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p27 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p27 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p27 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p27 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p27 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p27 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p27 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p27 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP27 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP27.has(k)) errors.push(`${course}: duplicate p27 row across union ${k}`);
    haveKeysP27.add(k);
  }
  const haveVidsP27 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP27.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p27 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p27 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP27 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP27 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP27.size,
    specPointsUnmapped: specByCode.size - allSpecsP27.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP27.size,
    videosUnmapped: content.videos.length - mappedVidsP27.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p27Lane = {
    lane: P27_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p27Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p27 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p27 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p27.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP27 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP27.includes("p27-residual-wave") ? baseLaneP27 : baseLaneP27 + " + p27-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p27 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P28 residual-wave judgment lane =====
// The P28 residual wave (owner-scoped: the THIRD PASS tier of record — the P27
// closeout's named next-lane candidates 4GE1 158 / WCH 105 — 263 of the 1,826
// residual points, 14.4%, owner order "Proceed", 2026-12-13) — the 30 filed
// pools of the P28 filing PR (zero un-adjudicated admissions machine-checked —
// the P16 RESERVED lever stays unused) were admitted by the wave order per the
// P15..P27 convention, judgment tranche. 25,833 pool uploads dispositioned
// exactly-once; 74 owner-reviewed rows onto 2 courses (0 Tier B + 74 spec rows
// — the paper-question register law). Routing: the TOPIC-LECTURE gate at the
// committed P24 bar PLUS the two P28 MAPS OF RECORD — (1) the FIELDWORK-SKILLS
// ROUTE TABLE of record (the skills register section map for the duplicated
// S3.045..055 / S6.070..080 families: the skill-class head + the point-title
// agreement + the strict unique-best; THE SKILLS-CO-BIND RULE: a pure-skills
// face binds ALL UNBOUND faces of its duplicated family — the skill text is
// duplicated spine content, NOT evidential ambiguity; the P26 envelope
// tie-break continues to govern ladder ties) — the P27 closeout's named 4GE1
// unlock; (2) the WCH SIBLING-FACE ROUTE TABLE of record (the named
// entropy/carbonyl unlock: the df1-FREE ALL-POINTS BEST-MATCH over ALL spine
// points with duplicate-coverage discipline — a title whose honest best is a
// MAPPED sibling skips; the bind fires ONLY when the winner is unmapped and
// inside the named families and the title carries the family head). The
// SEVEN-RUN audit trail corrections of record (each disclosed): the run-2
// sharpened laws (the all-points re-base, the demo 8.26 calculation-class
// forbid, the point-frame guards 8.26/2.7/10.8/5.4/1.4/12.x/8.16/19.10/18.1/
// 15.14/15.21/15.18/15.19/9.3/8.1, the named duplicate-coverage/off-spine dies
// zwitterion/Grignard/molecule-mass/1H-NMR/nitrile-reduction/diol/KCN/
// halogenoalkane-ammonia/ester-hydrolysis), the run-3 frames (8.28/10.17), the
// run-4 corrections (the 18.1 two-set evidence frame, the acid+carbonate and
// alcohol-oxidation dies), the run-5 correction (the demo 8.14
// 'dioxide-substring' forbid — 'carbon dioxide' matched the unanchored oxide
// regex), the run-6 corrections (the S9.116/S9.121/S4.195 SUBJECT frames — the
// maths histogram/direct-proportion and physics energy-dissipation faces die;
// the statistical-family geography-frame; the bare-sketching head) -> run-7 74
// VERIFIED. The P28B partition is the committed design:
// ial-chemistry-17 rides the P28B append-after-inherit section (the P4-inherit
// child of cie-a-level-chemistry-25 — the P21B/P22B/P24B/P25B/P26B/P27B shape);
// igcse-geography-19 rides THIS direct section (pre-inherit).
const P28 = [
  "igcse-geography-19",
];
const P28_LANE_NAME = "external-channels-p28 (p28-residual-wave judgment lane, owner-scoped: the THIRD PASS tier of record — the P27 closeout's named next-lane candidates: igcse-geography-19 158 left (the fieldwork-skills bindable faces + the topic-point remainder) / ial-chemistry-17 105 left (the entropy/carbonyl sibling faces the df1 bar honestly skips + the analysis faces) — 263 of the 1,826 residual points, 14.4% — the 165-query all-new sweep (0 collisions vs the TWELVE caches, 720 unique prior strings; 1,203 distinct channels = 899 truly new + 304 known/sentinel) + the identity gate 30/30 + the enumeration 25,833 uploads + the register gate 30 filed (13 T1 + 17 T2 thin/sentinel-disclosed) + the sweep-level honest drops ledgered + 11 sentinel re-proposals WITH disclosure per the P22 Burdett promotion law (professor-dave-explains x45 deficit-point hits — the highest WCH sentinel density; jcgeogsupport/mrs-geography p17; pimlico/mrs-davies/geography-masterclass p25; najam/khan-organic/wayne-breslyn/melissa/tyler) — the sentinel geography field re-proposals directly address the P25 structural-0-bind call of record; the P28 JUDGMENT LAWS of record (the SEVEN-RUN audit trail, all corrections disclosed): the TOPIC-LECTURE gate (route B the verbatim adjacent bigram, both tokens df<=2 with >=1 at df==1; route T >=3 agreeing tokens with >=1 defining df==1 token; unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the FIELDWORK-SKILLS ROUTE TABLE of record (the skills register section map + the SKILLS-CO-BIND RULE over the duplicated S3/S6 families — the P27 closeout's named 4GE1 unlock), the WCH SIBLING-FACE ROUTE TABLE of record (the df1-FREE ALL-POINTS BEST-MATCH restricted to the named entropy/carbonyl families with duplicate-coverage discipline — the P27 closeout's named WCH unlock), the DEFINING-TOKEN rule, the ALL-POINTS BEST-MATCH rule, the GENERIC-META blocklist + the structural STOP, the standing gates (the WCH CORE-PRACTICAL gate P25, the spec-code gate pass 2, the DEMONSTRATION route table P26, the 4GE1 NAMED-CASE-STUDY gate P26, the REGISTER-GATES-BEFORE-BOARD-SKIPS ordering P26, the envelope tie-break P26), the SEVEN-RUN audit corrections (the run-2 sharpened laws: the all-points re-base, the demo 8.26 calculation-class forbid, the point-frame guards, the named duplicate-coverage/off-spine dies; the run-3 frames; the run-4 two-set 18.1 evidence frame + the acid+carbonate/alcohol-oxidation dies; the run-5 8.14 dioxide-substring forbid; the run-6 S9.116/S9.121/S4.195 subject frames + the statistical-family geography-frame + the bare-sketching head), the paper-question register law (Tier B = 0 of record), the oEmbed handle-resolution identity law (67 handle-form author_url rows resolved via the page-identity gate, 0 unresolved), the thumbnail-liveness fallbacks disclosed (7 — the P19..P27 null-payload precedent); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";
for (const course of P28) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p28.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p28.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p28 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));
  if (!existsSync(join(MAPDIR, `${course}.json`)))
    throw new Error(`${course}: p28 targets only existing covered courses — content file missing`);

  // p28 rows — drop prior rows by video id and the prior p28 lane entry before
  // re-appending, so a re-emit from post-p28 state is a no-op. The lane-name
  // token 'p28-residual-wave judgment lane' is DISTINCT from the P18/P21 lane names.
  const p28Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p28Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p28-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p28 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p28 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p28 paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p28 anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p28 paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p28 paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p28 anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p28 row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p28 spec rows must carry non-empty specs (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p28 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p28 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p28 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP28 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP28.has(k)) errors.push(`${course}: duplicate p28 row across union ${k}`);
    haveKeysP28.add(k);
  }
  const haveVidsP28 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP28.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p28 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p28 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP28 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP28 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP28.size,
    specPointsUnmapped: specByCode.size - allSpecsP28.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP28.size,
    videosUnmapped: content.videos.length - mappedVidsP28.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p28Lane = {
    lane: P28_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p28Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p28 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p28 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p28.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP28 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP28.includes("p28-residual-wave") ? baseLaneP28 : baseLaneP28 + " + p28-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p28 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, pre-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P4 inheritance lane =====
// 35 child courses derive their external lane from ONE parent course's
// owner-approved rows via the committed containment map. Child spec -> best
// parent spec at containment >= 0.55 (and >= 3 informative tokens, else the
// match is degenerate); every parent row bound to that parent spec is
// re-emitted against the child spec with method inherited-external.
const inhMap = JSON.parse(readFileSync(join(VIDEOS, "drafts/_p4/inheritance-map.json"), "utf8"));
const inhVerdicts = JSON.parse(readFileSync(join(VIDEOS, "drafts/_p4/owner-review-verdicts.p4-inherit.json"), "utf8"));
for (const [child, entry] of Object.entries(inhMap.parents)) {
  const parent = entry.parent;
  // Parent state is read from the EMITTED parent content file (written by the main
  // loop above): its videos array is the full assembled union (site + external
  // lanes) and its mappings the reviewed union. Only external-method rows are
  // eligible for inheritance; video entries resolve from the union (a P2B external
  // row may legitimately reference a site-lane video entry).
  const pcontent = JSON.parse(readFileSync(join(MAPDIR, `${parent}.json`), "utf8"));
  const prows = pcontent.mappings.filter((r) => r.method === "llm-draft-external");
  const pvideos = [...pcontent.videos];
  for (const r of prows) {
    if (r.reviewed !== true)
      errors.push(`p4-inherit ${child}: parent ${parent} row ${r.video} not reviewed:true`);
    if (r.confidence === "high")
      errors.push(`p4-inherit ${child}: parent ${parent} row ${r.video} is high — title-only posture violated`);
  }
  const spine = JSON.parse(readFileSync(join(SPINES, `${child}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(child, spine);
  for (const cspec of Object.keys(entry.specMap))
    if (!specByCode.has(cspec)) errors.push(`p4-inherit ${child}: specMap code ${cspec} not in child spine`);
  if (errors.length) break;

  // derive: video -> set of child specs triggered via mapped parent specs
  const rowsByVideo = new Map();
  for (const [cspec, m] of Object.entries(entry.specMap)) {
    for (const prow of prows) {
      if (prow.specs.includes(m.parentSpec)) {
        if (!rowsByVideo.has(prow.video)) rowsByVideo.set(prow.video, new Set());
        rowsByVideo.get(prow.video).add(cspec);
      }
    }
  }
  const primaryRow = new Map(prows.map((r) => [r.video, r]));
  const videos = pvideos.filter((v) => rowsByVideo.has(v.id));
  const mappings = [...rowsByVideo.entries()].map(([vid, specs]) => {
    const prow = primaryRow.get(vid) || prows.find((r) => r.video === vid);
    return {
      video: vid, lessonRef: null, lessonUrl: null, specs: [...specs].sort(),
      confidence: prow.confidence === "high" ? "medium" : prow.confidence,
      evidence: prow.evidence
        + ` (inherited from the owner-approved ${parent} external lane via spec-title containment >= ${inhMap.threshold}; Videos/drafts/_p4/inheritance-map.json)`,
      method: "inherited-external", reviewed: true, boardMismatch: true,
      reviewer: inhVerdicts.reviewer, reviewedUtc: inhVerdicts.ruledUtc,
      inherit: { from: parent, threshold: inhMap.threshold, map: "Videos/drafts/_p4/inheritance-map.json" },
    };
  });
  for (const m of mappings) {
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`p4-inherit ${child}: bad video id ${m.video}`);
    if (m.method !== "inherited-external") errors.push(`p4-inherit ${child}: bad method (${m.video})`);
    for (const code of m.specs)
      if (!specByCode.has(code)) errors.push(`p4-inherit ${child}: spec ${code} not in spine (${m.video})`);
  }
  if (new Set(videos.map((v) => v.id)).size !== videos.length)
    errors.push(`p4-inherit ${child}: duplicate video ids`);
  if (errors.length) break;

  const allSpecs = new Set(mappings.flatMap((m) => m.specs));
  const coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecs.size,
    specPointsUnmapped: specByCode.size - allSpecs.size,
    videosTotal: videos.length, videosMapped: videos.length, videosUnmapped: 0,
    mappingRows: mappings.length,
    byConfidence: {
      high: 0,
      medium: mappings.filter((m) => m.confidence === "medium").length,
      low: mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const parentPaths = P2E.includes(parent)
    ? [`Videos/drafts/${parent}/video-map.draft.external.json`, `Videos/drafts/${parent}/video-map.draft.external-p2e.json`]
    : [`Videos/drafts/${parent}/video-map.draft.external.json`];
  const content = {
    schema: "hub.video-map/1",
    course: child,
    qual: pcontent.qual,
    source: {
      provider: `inherited (${pcontent.source.external ? pcontent.source.external.provider : pcontent.source.provider})`,
      label: child,
      method: `deterministic spec-title-containment inheritance (>= ${inhMap.threshold}, min 3 informative tokens) of the owner-approved external-lane rows of ${parent}; map: Videos/drafts/_p4/inheritance-map.json; no new LLM mapping decisions`,
      enumeratedUtc: pcontent.source.external ? pcontent.source.external.enumeratedUtc : pcontent.source.enumeratedUtc,
    },
    review: {
      task: inhVerdicts.task,
      ruledUtc: inhVerdicts.ruledUtc,
      ruling: inhVerdicts.source,
      reviewer: inhVerdicts.reviewer,
      evidenceBasis: inhVerdicts.evidenceBasis,
      rowsApproved: mappings.length,
      rowsRejected: 0,
      rejects: [],
      lanes: [{
        lane: `inherited-external (from ${parent})`, task: inhVerdicts.task,
        ruling: inhVerdicts.source, reviewer: inhVerdicts.reviewer, ruledUtc: inhVerdicts.ruledUtc,
        evidenceBasis: inhVerdicts.evidenceBasis,
        rowsApproved: mappings.length, rowsRejected: 0, rejects: [],
      }],
      selfReviewNote:
        "Inherited rows derive deterministically from owner-approved parent rows; the containment map is "
        + "committed and spot-checked (owner chat 2026-11-09 'approve and review yourself'). The parent "
        + "lanes carry the title-only evidence rulings; below-threshold child specs stay honestly unmapped.",
    },
    videos,
    mappings,
    coverage,
    inputs: {
      spine: { file: `apps/hub/spines/${child}.json`, sha256: sha256(join(SPINES, `${child}.json`)) },
      inheritanceMap: {
        repo: "SyllabAI/syllabai-resources", path: "Videos/drafts/_p4/inheritance-map.json",
        task: inhVerdicts.task, reviewAppliedUtc: inhVerdicts.ruledUtc,
      },
      parentDraft: { repo: "SyllabAI/syllabai-resources", course: parent, paths: parentPaths, task: inhVerdicts.task },
    },
    generatedUtc: new Date().toISOString(),
  };
  writeFileSync(join(MAPDIR, `${child}.json`), JSON.stringify(content, null, 1) + "\n");
  registry.courses[child] = {
    videos: coverage.videosTotal,
    mapped: coverage.videosMapped,
    shelf: null,
    lane: "external-channels (inherited)",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${child}: SHIPPED (inherited from ${parent}) specs ${coverage.specPointsMapped}/${coverage.specPointsTotal} · videos ${coverage.videosMapped}/${coverage.videosTotal} · rows ${coverage.mappingRows} (${coverage.byConfidence.medium}M/${coverage.byConfidence.low}L) · 0 reviewed:false in content`
  );
}

// ================================================= P7B — ial append-after-inherit =====
// The three ial courses are inherit children: the inherit section above rebuilds
// their files fresh, so their P7 rows cannot be appended before it. Same lane,
// same drafts, the P2F shape (append after inherit, before P2F anchors).
for (const course of P7B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p7.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p7.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p7 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p7 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p7 row missing method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p7 row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p7 rows are spec rows — specs must be non-empty (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p7 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p7 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP7b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP7b.has(k)) errors.push(`${course}: duplicate p7 row across union ${k}`);
    haveKeysP7b.add(k);
  }
  const haveVidsP7b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP7b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p7 video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP7b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP7b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP7b.size,
    specPointsUnmapped: specByCode.size - allSpecsP7b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP7b.size,
    videosUnmapped: content.videos.length - mappedVidsP7b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p7bLane = {
    lane: "external-channels-p7 (remaining channel pools)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p7bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p7 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p7 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p7.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP7b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP7b.includes("p7-channel-pools") ? baseLaneP7b : baseLaneP7b + " + p7-channel-pools",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p7 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} remaining-channel-pools rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P9B — inherit-child append-after-inherit =====
// The two inherit-CHILD courses that carry P9 rows (cie-igcse-maths-25-core from
// bare-0580-derived Tier A rows routed onto the core spine, and
// igcse-maths-a-modular-24-higher-unit-1 from 4XMA modular-sample walkthroughs)
// are rebuilt fresh by the inherit section above — their P9 rows cannot be
// appended before it. Same lane, same drafts, the P7B shape.
for (const course of P9B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p9.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p9.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p9 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p9 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p9b rows are spec rows — unexpected method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p9b row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p9b rows are spec rows — specs must be non-empty (${m.video})`);
    if (m.confidence !== "medium" && m.confidence !== "low")
      errors.push(`${course}: p9b rows are medium/low (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p9 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p9 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP9b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP9b.has(k)) errors.push(`${course}: duplicate p9 row across union ${k}`);
    haveKeysP9b.add(k);
  }
  const haveVidsP9b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP9b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p9 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p9 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP9b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP9b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP9b.size,
    specPointsUnmapped: specByCode.size - allSpecsP9b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP9b.size,
    videosUnmapped: content.videos.length - mappedVidsP9b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p9bLane = {
    lane: "external-channels-p9 (mr-hassaans-maths completion)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p9bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p9 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p9 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p9.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP9b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP9b.includes("p9-mrhassans") ? baseLaneP9b : baseLaneP9b + " + p9-mrhassans",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p9 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} mr-hassaans-maths rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P11B — inherit-child append-after-inherit =====
// cie-as-physics-25 is an inherit CHILD (rebuilt fresh by the inherit section
// above), so its P11 rows (James Gan 9702 chapter series) cannot be appended
// before it. Same lane, same drafts, the P7B shape.
const P11B = ["cie-as-physics-25"];
for (const course of P11B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p11.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p11.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p11 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section derived rows
  // for these videos from the PARENT's fresh P11 rows (cie-a-level-physics-25
  // gained the same James Gan pool). Drop prior rows by video id and the prior
  // p11 lane entry before re-appending so the replay is a no-op.
  const p11bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p11bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("multi-cluster uncovered-course")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p11 row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external")
      errors.push(`${course}: p11b rows are spec rows — unexpected method (${m.video})`);
    if (m.boardMismatch !== true)
      errors.push(`${course}: p11b row must carry boardMismatch:true (${m.video})`);
    if (!m.specs || m.specs.length === 0)
      errors.push(`${course}: p11b rows are spec rows — specs must be non-empty (${m.video})`);
    if (m.confidence !== "medium" && m.confidence !== "low")
      errors.push(`${course}: p11b rows are medium/low (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p11 video id ${m.video}`);
    for (const code of m.specs || [])
      if (!specByCode.has(code)) errors.push(`${course}: p11 spec ${code} not in spine (${m.video})`);
  }
  const haveKeysP11b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP11b.has(k)) errors.push(`${course}: duplicate p11 row across union ${k}`);
    haveKeysP11b.add(k);
  }
  const haveVidsP11b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP11b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p11 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p11 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP11b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP11b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP11b.size,
    specPointsUnmapped: specByCode.size - allSpecsP11b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP11b.size,
    videosUnmapped: content.videos.length - mappedVidsP11b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p11bLane = {
    lane: "external-channels-p11 (multi-cluster uncovered-course lane: fourteen channel pools)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p11bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p11 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p11 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p11.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP11b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP11b.includes("p11-multicluster") ? baseLaneP11b : baseLaneP11b + " + p11-multicluster",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p11 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} multi-cluster rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P13B — inherit-child append-after-inherit =====
// cie-as-chemistry-25 and cie-as-physics-25 are inherit CHILDREN (rebuilt fresh
// by the inherit section above), so their direct P13 rows (the AS-register
// chemistry walkthrough corpus; the Paper-22 physics walkthrough anchor) cannot
// be appended before it. Same lane, same drafts, the P11B shape. Unlike P11B
// these drafts may carry BOTH methods (paper-code anchors + spec rows), so the
// validation mirrors the P12 section's dual law.
const P13B = ["cie-as-chemistry-25", "cie-as-physics-25"];
for (const course of P13B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p13.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p13.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p13 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P13 rows; drop prior rows by video id
  // and the prior p13 lane entry before re-appending so the replay is a no-op.
  const p13bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p13bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("Alt Academy family lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p13 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p13 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p13b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p13b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p13b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p13b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p13b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p13b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p13b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p13b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p13 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p13b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP13b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP13b.has(k)) errors.push(`${course}: duplicate p13 row across union ${k}`);
    haveKeysP13b.add(k);
  }
  const haveVidsP13b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP13b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p13 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p13 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP13b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP13b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP13b.size,
    specPointsUnmapped: specByCode.size - allSpecsP13b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP13b.size,
    videosUnmapped: content.videos.length - mappedVidsP13b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p13bLane = {
    lane: "external-channels-p13 (Alt Academy family lane: 9701/9708/9709/9702/9700/9706/9609 CIE-native hub + 8 subject channels)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p13bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p13 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p13 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p13.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP13b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP13b.includes("p13-alt-academy") ? baseLaneP13b : baseLaneP13b + " + p13-alt-academy",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p13 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} alt-academy rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P14B — inherit-child append-after-inherit =====
// Five P4 inherit CHILDREN carry DIRECT P14 rows (scripts/p14/p14-courses.json is the
// committed partition of record): cie-as-biology-25, cie-as-chemistry-25,
// cie-as-physics-25, cie-igcse-maths-25-core and ial-chemistry-17 are rebuilt fresh by
// the inherit section above (their parent courses gained P14 rows in the P14 section —
// a-level bio/chem/phys, 25-extended and igcse-chemistry-19), so the children's own
// drafts (the 9702 AS session-walkthrough corpus, the Assil IAL unit-paper anchors, the
// 25-core M1/M2 papers) cannot be appended before it. Same lane, same drafts, the
// P11B/P13B shape. These drafts carry BOTH methods (paper-code anchors + spec rows), so
// the validation mirrors the P13B dual law.
const P14B = ["cie-as-biology-25", "cie-as-chemistry-25", "cie-as-physics-25", "cie-igcse-maths-25-core", "ial-chemistry-17"];
for (const course of P14B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p14.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p14.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p14 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P14 rows; drop prior rows by video id
  // and the prior p14 lane entry before re-appending so the replay is a no-op.
  const p14bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p14bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("channel recon judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p14 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p14 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p14b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p14b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p14b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p14b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p14b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p14b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p14b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p14b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p14 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p14b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP14b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP14b.has(k)) errors.push(`${course}: duplicate p14 row across union ${k}`);
    haveKeysP14b.add(k);
  }
  const haveVidsP14b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP14b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p14 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p14 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP14b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP14b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP14b.size,
    specPointsUnmapped: specByCode.size - allSpecsP14b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP14b.size,
    videosUnmapped: content.videos.length - mappedVidsP14b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p14bLane = {
    lane: P14_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p14bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p14 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p14 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p14.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP14b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP14b.includes("p14-channel-recon") ? baseLaneP14b : baseLaneP14b + " + p14-channel-recon",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p14 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} channel-recon rows, post-inherit) · 0 reviewed:false in content`
  );
}


// ================================================= P15B — inherit-child append-after-inherit =====
// Eleven P4 inherit CHILDREN carry DIRECT P15 rows (scripts/p15/p15-courses.json is the
// committed partition of record): the 0654 co-ordinated-sciences trio, ial-physics-19,
// ial-biology-18, ial-chemistry-17, igcse-maths-a-18-foundation and the igcse-maths-a-modular-24
// units x4 are rebuilt fresh by the inherit section above (their parent courses gained P15 rows
// in the P15 section — the single-science IGCSE trio, maths-a-18-higher and the other P15 pre
// courses), so the children's own drafts (the 0654/0653 shared-paper anchors, the Doctor-No WPH
// unit-paper anchors, Hosni's WBI unit anchors, the Math Pad modular-unit walkthroughs) cannot
// be appended before it. Same lane, same drafts, the P11B/P13B/P14B shape. These drafts carry
// BOTH methods (paper-code anchors + spec rows), so the validation mirrors the P14B dual law.
const P15B = [
  "cie-igcse-science-co-ordinated-sciences-double-award-23-biology",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-chemistry",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-physics",
  "ial-biology-18",
  "ial-chemistry-17",
  "ial-physics-19",
  "igcse-maths-a-18-foundation",
  "igcse-maths-a-modular-24-foundation-unit-1",
  "igcse-maths-a-modular-24-foundation-unit-2",
  "igcse-maths-a-modular-24-higher-unit-1",
  "igcse-maths-a-modular-24-higher-unit-2",
];
for (const course of P15B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p15.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p15.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p15 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P15 rows; drop prior rows by video id
  // and the prior p15 lane entry before re-appending so the replay is a no-op.
  const p15bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p15bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("discovery judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p15 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p15 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p15b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p15b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p15b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p15b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p15b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p15b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p15b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p15b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p15 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p15b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP15b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP15b.has(k)) errors.push(`${course}: duplicate p15 row across union ${k}`);
    haveKeysP15b.add(k);
  }
  const haveVidsP15b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP15b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p15 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p15 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP15b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP15b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP15b.size,
    specPointsUnmapped: specByCode.size - allSpecsP15b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP15b.size,
    videosUnmapped: content.videos.length - mappedVidsP15b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p15bLane = {
    lane: P15_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p15bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p15 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p15 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p15.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP15b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP15b.includes("p15-discovery") ? baseLaneP15b : baseLaneP15b + " + p15-discovery",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p15 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} discovery rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P16 lit-21 opening lane =====
// Owner chat 2026-11-20: "open lit-21" — the P12 terminal declaration is
// overturned for cie-igcse-english-literature-21 (this course ONLY), and the
// 252 RESERVED lit-0475 titles (P14 IGCSESUCCESS 0475 x9 + P15 Claire's Notes
// x243) are adjudicated onto the freshly opened course. Class W set-text work
// binds over the 0475 2023-2025 set-text spine (Songs of Ourselves Vol 1 P4 /
// Vol 2 P3 / Vol 2 P4, the Ted Hughes 15 two-per-line pairs, the prose novels,
// the Stories of Ourselves Vol 2 per-year lists, the per-year drama set
// texts): a title naming a set-text WORK binds EVERY spec point carrying that
// work — multi-year occurrences disclosed per row (the P13 shared-unit
// precedent). Match rule suffix-anchored (span == work, span ends with the
// work at a word boundary, or the title dropped a leading article;
// mid-phrase coincidences like 'night sweat' inside 'The Man with Night
// Sweats' do NOT bind). Confidence medium on author+work verbatim titles, low
// under the title-only posture (work-only scene commentary, multi-work tips
// rows as ONE multi-spec row — the four-gate topic-lecture class analog);
// boardMismatch true on every spec row (the committed builder law). oEmbed
// identity 100/100 author==channel-of-record (0 fallbacks). Honest skips 152
// ledgered (scripts/p16/skips.json by class: guidance/skills 15, out-of-spine
// board 16, character-study 15, no-set-text 106). No paper-code anchors (no
// session codes in the reserved titles) — every row is a spec row.
// Fresh-create (the P12 shape): the course has no video-map file; lit-21
// takes no inherit rows (no containment children), so no P16B section.
const P16 = ["cie-igcse-english-literature-21"];
for (const course of P16) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p16.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p16.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p16 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const contentPath = join(MAPDIR, `${course}.json`);
  let content;
  if (existsSync(contentPath)) {
    content = JSON.parse(readFileSync(contentPath, "utf8"));
    if (!content.review) errors.push(`${course}: existing content file has no review block`);
    if (!content.inputs) errors.push(`${course}: existing content file has no inputs block`);
    if (errors.length) break;
  } else {
    content = {
      schema: "hub.video-map/1",
      course,
      qual: draft.qual,
      source: {
        provider: draft.source.provider,
        label: course,
        method: draft.source.method,
        enumeratedUtc: draft.source.enumeratedUtc,
      },
      review: {
        task: verdicts.task,
        ruledUtc: verdicts.ruledUtc,
        ruling: verdicts.source,
        reviewer: verdicts.reviewer,
        evidenceBasis: verdicts.evidenceBasis,
        rowsApproved: 0,
        rowsRejected: (verdicts.rejects || []).length,
        rejects: REJECTS_OF(verdicts, verdicts.task),
      },
      videos: [],
      mappings: [],
      coverage: null,
      inputs: {
        spine: { file: `apps/hub/spines/${course}.json`, sha256: sha256(join(SPINES, `${course}.json`)) },
      },
      generatedUtc: new Date().toISOString(),
    };
  }

  // idempotency (the P2B law, video-keyed): the draft is the only source for
  // p16 rows — drop prior p16-lane rows (by video id) and the prior p16 lane
  // entry before re-appending, so a re-emit from post-p16 state is a no-op.
  const p16Vids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p16Vids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("lit-21 opening lane")
  );
  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p16 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p16 video id ${m.video}`);
    if (m.method === "llm-draft-external") {
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p16 spec rows must carry non-empty specs (${m.video})`);
      if (m.boardMismatch !== true)
        errors.push(`${course}: p16 spec rows carry the title-only posture — boardMismatch must be true (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p16 spec rows are medium/low — high would violate the inherit posture (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p16 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p16 row has unexpected method ${m.method} (${m.video})`);
    }
  }
  const haveKeysP16 = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP16.has(k)) errors.push(`${course}: duplicate p16 row across union ${k}`);
    haveKeysP16.add(k);
  }
  const haveVidsP16 = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP16.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p16 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p16 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP16 = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP16 = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP16.size,
    specPointsUnmapped: specByCode.size - allSpecsP16.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP16.size,
    videosUnmapped: content.videos.length - mappedVidsP16.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p16Lane = {
    lane: "external-channels-p16 (lit-21 opening lane: the P12 terminal declaration overturned by owner decision \"open lit-21\" 2026-11-20 — the P14+P15 RESERVED lit-0475 sets adjudicated onto the freshly opened course; Class W set-text work binds: Songs of Ourselves Vol 1 P4 / Vol 2 P3 / Vol 2 P4 poem guides, the Ted Hughes 15 pair-lines, Othello / A Midsummer Night's Dream / Journey's End / Twelfth Night / A Streetcar Named Desire scene commentary, the Stories of Ourselves Vol 2 story guides)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p16Lane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p16 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p16 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p16.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(contentPath, JSON.stringify(content, null, 1) + "\n");
  const baseLaneP16 = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP16.includes("p16-lit21") ? baseLaneP16 : baseLaneP16 + " + p16-lit21",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p16 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} lit-21 opening rows) · 0 reviewed:false in content`
  );
}

// ================================================= P2F Edexcel-native lane =====
// 4 courses gain ANCHOR rows (docs/ANCHOR-GRANULARITY.md): course-level
// past-paper walkthroughs bound by machine-verified Edexcel paper codes
// (method "paper-code", confidence high, boardMismatch false — same-board) and
// topic-level rows by idf containment (tier 1 >= 3 tokens >= 0.55 medium;
// tier 2 >= 2 idf-distinctive tokens low). Anchor rows carry specs:[] and
// lessonRef:null — ZERO spec weight (accounting rule §4): coverage numerators
// stay lesson-level-only. Appends onto the file the sections above just wrote
// (main loop for igcse-chemistry-19, P4 inherit section for the IAL trio);
// upstream sections always rewrite fresh, so a full re-run stays idempotent.
const P2F = ["ial-biology-18", "ial-chemistry-17", "ial-physics-19", "igcse-chemistry-19"];
const ANCHOR_LEVELS = new Set(["course", "topic", "subtopic", "subject"]);
for (const course of P2F) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p2f.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p2f.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p2f reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const nodeByCode = new Map(spine.curriculum.nodes.map((n) => [n.code, n]));
  const specTotal = spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").length;
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p2f row leaking into content (${m.video})`);
    if (m.method !== "llm-draft-external" && m.method !== "paper-code")
      errors.push(`${course}: p2f row has unexpected method (${m.video})`);
    if (typeof m.boardMismatch !== "boolean")
      errors.push(`${course}: p2f row must carry boardMismatch — same-board paper-code rows are legitimately false (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p2f video id ${m.video}`);
    const a = m.anchor;
    if (!a || !ANCHOR_LEVELS.has(a.level))
      errors.push(`${course}: p2f row must carry anchor.level in course|topic|subtopic|subject (${m.video})`);
    else if (a.level === "course" && a.ref !== course)
      errors.push(`${course}: p2f course anchor ref must be the course itself (${m.video})`);
    else if (a.level === "topic" || a.level === "subtopic") {
      const n = nodeByCode.get(a.ref);
      if (!n || n.family !== a.level.toUpperCase())
        errors.push(`${course}: p2f anchor ${a.ref} is not a ${a.level.toUpperCase()} node in the spine (${m.video})`);
      if (m.specs.length !== 0 || m.lessonRef != null)
        errors.push(`${course}: p2f anchor rows carry specs:[] and lessonRef:null (${m.video})`);
    }
  }
  const haveKeys = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeys.has(k)) errors.push(`${course}: duplicate p2f row across union ${k}`);
    haveKeys.add(k);
  }
  const haveVids = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVids.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p2f video ${v.id} missing provider/watchUrl`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecs = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVids = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specTotal,
    specPointsMapped: allSpecs.size,
    specPointsUnmapped: specTotal - allSpecs.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVids.size,
    videosUnmapped: content.videos.length - mappedVids.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p2fLane = {
    lane: "external-channels-p2f (edexcel-native anchors)", task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p2fLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p2f = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p2f = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p2f.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLane = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLane.includes("ednative-p2f") ? baseLane : baseLane + " + ednative-p2f",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p2f specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} anchor rows, zero spec weight) · 0 reviewed:false in content`
  );
}

// ================================================= P17B — inherit-child append-after-inherit =====
// Fifteen P4 inherit CHILDREN carry DIRECT P17 rows (scripts/p17/p17-courses.json is
// the committed partition of record): the 0607 international-maths pair, the IAL trio
// (the Pearson-pipe unit-paper anchors), the igcse-maths-a-18-foundation + modular-24
// maths units x4 (4WM1/4WM2 sample assessments + modular routing), the modular chemistry
// units x2 (4WCH1/4WCH2) and the igcse-science-double-award-17 trio (4SD0 dual-coded
// anchors) are rebuilt fresh by the inherit section above (their parent courses gained
// P17 rows in the P17 section — igcse-maths-a-18-higher, igcse-physics-19, igcse-chemistry-19,
// cie-igcse-biology-23 and the other P17 pre courses), so the children's own drafts cannot
// be appended before it. Same lane, same drafts, the P11B/P13B/P14B/P15B shape. These
// drafts carry BOTH methods, so the validation mirrors the P15B dual law.
const P17B = [
  "cie-igcse-maths-international-maths-23-core",
  "cie-igcse-maths-international-maths-23-extended",
  "ial-biology-18",
  "ial-chemistry-17",
  "ial-physics-19",
  "igcse-chemistry-modular-24-unit-1",
  "igcse-chemistry-modular-24-unit-2",
  "igcse-maths-a-18-foundation",
  "igcse-maths-a-modular-24-foundation-unit-1",
  "igcse-maths-a-modular-24-foundation-unit-2",
  "igcse-maths-a-modular-24-higher-unit-1",
  "igcse-maths-a-modular-24-higher-unit-2",
  "igcse-science-double-award-17-biology",
  "igcse-science-double-award-17-chemistry",
  "igcse-science-double-award-17-physics",
];
for (const course of P17B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p17.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p17.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p17 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P17 rows; drop prior rows by video id
  // and the prior p17 lane entry before re-appending so the replay is a no-op.
  const p17bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p17bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("gap-profile judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p17 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p17 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p17b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p17b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p17b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p17b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p17b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p17b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p17b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p17b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p17 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p17b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP17b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP17b.has(k)) errors.push(`${course}: duplicate p17 row across union ${k}`);
    haveKeysP17b.add(k);
  }
  const haveVidsP17b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP17b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p17 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p17 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP17b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP17b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP17b.size,
    specPointsUnmapped: specByCode.size - allSpecsP17b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP17b.size,
    videosUnmapped: content.videos.length - mappedVidsP17b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p17bLane = {
    lane: P17_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p17bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p17 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p17 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p17.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP17b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP17b.includes("p17-gap-profile") ? baseLaneP17b : baseLaneP17b + " + p17-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p17 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} gap-profile rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P18B — inherit-child append-after-inherit =====
// Thirteen P4 inherit CHILDREN carry DIRECT P18 rows (scripts/p18/p18-courses.json is
// the committed partition of record): the IAL trio, the AS trio (9700/9701/9702 papers
// 1-3), igcse-maths-25-core (0580 core routing), the igcse-maths-a-18-foundation +
// modular-24 maths unit-1 pair (4MA1 dual-tier binds), and the igcse-science-double-
// award-17 trio (4SD0/Ed-IGCSE anchors) are rebuilt fresh by the inherit section above
// (their parent courses gained P18 rows in the P18 section — igcse-maths-a-18-higher,
// igcse-physics-19, igcse-chemistry-19, cie-igcse-biology-23 and the other P18 pre
// courses), so the children's own drafts cannot be appended before it. Same lane, same
// drafts, the P11B/P13B/P14B/P15B/P17B shape. These drafts carry BOTH methods, so the
// validation mirrors the P15B/P17B dual law.
const P18B = [
  "cie-as-biology-25",
  "cie-as-chemistry-25",
  "cie-as-physics-25",
  "cie-igcse-maths-25-core",
  "ial-biology-18",
  "ial-chemistry-17",
  "ial-physics-19",
  "igcse-maths-a-18-foundation",
  "igcse-maths-a-modular-24-foundation-unit-1",
  "igcse-maths-a-modular-24-higher-unit-1",
  "igcse-science-double-award-17-biology",
  "igcse-science-double-award-17-chemistry",
  "igcse-science-double-award-17-physics",
];
for (const course of P18B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p18.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p18.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p18 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P18 rows; drop prior rows by video id
  // and the prior p18 lane entry before re-appending so the replay is a no-op.
  const p18bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p18bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p18-residual-gap judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p18 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p18 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p18b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p18b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p18b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p18b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p18b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p18b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p18b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p18b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p18 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p18b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP18b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP18b.has(k)) errors.push(`${course}: duplicate p18 row across union ${k}`);
    haveKeysP18b.add(k);
  }
  const haveVidsP18b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP18b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p18 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p18 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP18b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP18b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP18b.size,
    specPointsUnmapped: specByCode.size - allSpecsP18b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP18b.size,
    videosUnmapped: content.videos.length - mappedVidsP18b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p18bLane = {
    lane: P18_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p18bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p18 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p18 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p18.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP18b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP18b.includes("p18-residual-gap") ? baseLaneP18b : baseLaneP18b + " + p18-residual-gap",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p18 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P19B — inherit-child append-after-inherit =====
// Nine P4 inherit CHILDREN carry DIRECT P19 rows (scripts/p19/p19-courses.json is
// the committed partition of record): the co-ordinated trio (the shared-0625-structure
// twin binds + the 0654 section-scoped binds), the international-maths-23 pair (0607
// paper anchors), ial-physics-19 (the spaced WPH form) and the igcse-science-double-
// award-17 trio (the 4SD0/Ed-IGCSE anchors) are rebuilt fresh by the inherit section
// above (their parent courses gained P19 rows in the P19 section — cie-igcse-biology-23,
// cie-igcse-maths-25-extended, igcse-biology-19 and the other P19 pre courses), so the
// children's own drafts cannot be appended before it. Same lane, same drafts, the
// P11B/P13B/P14B/P15B/P17B/P18B shape. These drafts carry BOTH methods, so the
// validation mirrors the P15B/P17B/P18B dual law.
const P19B = [
  "cie-igcse-maths-international-maths-23-core",
  "cie-igcse-maths-international-maths-23-extended",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-biology",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-chemistry",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-physics",
  "ial-physics-19",
  "igcse-science-double-award-17-biology",
  "igcse-science-double-award-17-chemistry",
  "igcse-science-double-award-17-physics"
];
for (const course of P19B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p19.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p19.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p20 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P19 rows; drop prior rows by video id
  // and the prior p20 lane entry before re-appending so the replay is a no-op.
  const p19bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p19bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p19-gap-profile judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p20 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p20 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p19b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p19b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p19b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p19b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p19b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p19b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p19b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p19b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p20 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p19b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP19b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP19b.has(k)) errors.push(`${course}: duplicate p20 row across union ${k}`);
    haveKeysP19b.add(k);
  }
  const haveVidsP19b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP19b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p20 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p20 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP19b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP19b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP19b.size,
    specPointsUnmapped: specByCode.size - allSpecsP19b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP19b.size,
    videosUnmapped: content.videos.length - mappedVidsP19b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p19bLane = {
    lane: P19_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p19bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p19 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p19 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p19.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP19b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP19b.includes("p20-gap-profile") ? baseLaneP19b : baseLaneP19b + " + p20-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p19 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, post-inherit) · 0 reviewed:false in content`
  );
}
// ================================================= P20B — inherit-child append-after-inherit =====
// Nine P4 inherit CHILDREN carry DIRECT P20 rows (scripts/p20/p20-courses.json is
// the committed partition of record): the co-ordinated trio (the shared-0625-structure
// twin binds + the 0654 section-scoped binds), the international-maths-23 pair (0607
// paper anchors), ial-physics-19 (the spaced WPH form) and the igcse-science-double-
// award-17 trio (the 4SD0/Ed-IGCSE anchors) are rebuilt fresh by the inherit section
// above (their parent courses gained P20 rows in the P20 section — cie-igcse-biology-23,
// cie-igcse-maths-25-extended, igcse-biology-19 and the other P20 pre courses), so the
// children's own drafts cannot be appended before it. Same lane, same drafts, the
// P11B/P13B/P14B/P15B/P17B/P18B shape. These drafts carry BOTH methods, so the
// validation mirrors the P15B/P17B/P18B dual law.
const P20B = [
  "cie-as-biology-25",
  "cie-as-chemistry-25",
  "cie-as-physics-25",
  "cie-igcse-maths-25-core",
  "cie-igcse-science-co-ordinated-sciences-double-award-23-physics",
  "cie-igcse-science-combined-science-23-chemistry",
  "cie-igcse-science-combined-science-23-physics",
  "ial-chemistry-17",
  "ial-physics-19",
  "igcse-physics-modular-24-unit-1",
  "igcse-physics-modular-24-unit-2",
];
for (const course of P20B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p20.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p20.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p20 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P20 rows; drop prior rows by video id
  // and the prior p20 lane entry before re-appending so the replay is a no-op.
  const p20bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p20bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p20-gap-profile judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p20 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p20 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p20b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p20b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p20b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p20b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p20b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p20b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p20b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p20b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p20 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p20b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP20b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP20b.has(k)) errors.push(`${course}: duplicate p20 row across union ${k}`);
    haveKeysP20b.add(k);
  }
  const haveVidsP20b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP20b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p20 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p20 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP20b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP20b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP20b.size,
    specPointsUnmapped: specByCode.size - allSpecsP20b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP20b.size,
    videosUnmapped: content.videos.length - mappedVidsP20b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p20bLane = {
    lane: P20_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p20bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p20 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p20 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p20.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP20b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP20b.includes("p20-gap-profile") ? baseLaneP20b : baseLaneP20b + " + p20-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p20 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-gap rows, post-inherit) · 0 reviewed:false in content`
  );
}
// ================================================= P21B — inherit-child append-after-inherit =====
// Three P4 inherit CHILDREN carry DIRECT P21 rows (scripts/p21/p21-courses.json is
// the committed partition of record): the IAL trio (ial-chemistry-17, ial-biology-18,
// ial-physics-19 — thinka's IAL rows and n-ali's WBI anchors bind the children
// directly, while zainul's IAL chemistry/physics question classes bind them too).
// The children are rebuilt fresh by the inherit section above (the cascade reads the
// EMITTED parents), so the children's own drafts cannot be appended before it. Same
// lane, same drafts, the P11B/.../P20B shape. These drafts carry BOTH methods, so
// the validation mirrors the P15B/P17B/P18B/P20B dual law.
const P21B = [
  "ial-biology-18",
  "ial-chemistry-17",
  "ial-physics-19",
];
for (const course of P21B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p21.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p21.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p21 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P20 rows; drop prior rows by video id
  // and the prior p20 lane entry before re-appending so the replay is a no-op.
  const p21bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p21bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p21-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p21 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p21 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p20b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p20b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p20b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p20b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p20b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p20b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p20b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p20b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p21 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p20b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP21b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP21b.has(k)) errors.push(`${course}: duplicate p21 row across union ${k}`);
    haveKeysP21b.add(k);
  }
  const haveVidsP21b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP21b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p21 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p21 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP21b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP21b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP21b.size,
    specPointsUnmapped: specByCode.size - allSpecsP21b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP21b.size,
    videosUnmapped: content.videos.length - mappedVidsP21b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p21bLane = {
    lane: P20_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p21bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p21 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p21 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p21.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP21b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP21b.includes("p20-gap-profile") ? baseLaneP21b : baseLaneP21b + " + p20-gap-profile",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p21 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P22B — inherit-child append-after-inherit =====
// Two P4 inherit CHILDREN carry DIRECT P22 rows (scripts/p22/p22-courses.json is
// the committed partition of record): ial-chemistry-17 (chemistry-with-tahsan's
// Edexcel A2 content register + unit-question anchors) and igcse-maths-a-18-
// foundation (bjj-education's 4MA1/1F question register + ahmad's foundation
// anchors). The children are rebuilt fresh by the inherit section above (the
// cascade reads the EMITTED parents), so the children's own drafts cannot be
// appended before it. Same lane, same drafts, the P11B/.../P21B shape. These
// drafts carry BOTH methods, so the validation mirrors the P15B/P17B/P18B/P20B/P21B
// dual law.
const P22B = [
  "ial-chemistry-17",
  "igcse-maths-a-18-foundation",
];
for (const course of P22B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p22.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p22.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p22 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P22 rows; drop prior rows by video id
  // and the prior p22 lane entry before re-appending so the replay is a no-op.
  const p22bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p22bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p22-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p22 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p22 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p22b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p22b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p22b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p22b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p22b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p22b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p22b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p22b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p22 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p22b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP22b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP22b.has(k)) errors.push(`${course}: duplicate p22 row across union ${k}`);
    haveKeysP22b.add(k);
  }
  const haveVidsP22b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP22b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p22 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p22 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP22b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP22b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP22b.size,
    specPointsUnmapped: specByCode.size - allSpecsP22b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP22b.size,
    videosUnmapped: content.videos.length - mappedVidsP22b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p22bLane = {
    lane: P22_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p22bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p22 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p22 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p22.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP22b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP22b.includes("p22-residual-wave") ? baseLaneP22b : baseLaneP22b + " + p22-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p22 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P24B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P24 rows (scripts/p24/p24-courses.json is
// the committed partition of record — the P24B correction of record: the first
// emit build ran the direct section with all three targets pre-inherit and the
// inherit cascade then rebuilt ial-biology-18 fresh from the EMITTED parent
// cie-a-level-biology-25, dropping its 47 direct rows): ial-biology-18 —
// lisa-the-science-tutor's Edexcel-IAL core-practical CP1..CP18 numbered register
// + the topic-explainer class, launchpad-learning's multi-board A-level biology
// register, biology-practicals-and-revision's practicals register, clever-cracker
// and jo-phillips' topic registers. The child is rebuilt fresh by the inherit
// section above (the cascade reads the EMITTED parents), so the child's own
// drafts cannot be appended before it. Same lane, same drafts, the
// P11B/.../P21B/P22B shape. These drafts carry the llm-draft-external method
// only (Tier B = 0 of record — the paper-question register law).
const P24B = [
  "ial-biology-18",
];
for (const course of P24B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p24.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p24.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p24 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P24 rows; drop prior rows by video id
  // and the prior p24 lane entry before re-appending so the replay is a no-op.
  const p24bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p24bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p24-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p24 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p24 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p24b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p24b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p24b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p24b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p24b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p24b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p24b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p24b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p24 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p24b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP24b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP24b.has(k)) errors.push(`${course}: duplicate p24 row across union ${k}`);
    haveKeysP24b.add(k);
  }
  const haveVidsP24b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP24b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p24 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p24 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP24b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP24b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP24b.size,
    specPointsUnmapped: specByCode.size - allSpecsP24b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP24b.size,
    videosUnmapped: content.videos.length - mappedVidsP24b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p24bLane = {
    lane: P24_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p24bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p24 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p24 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p24.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP24b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP24b.includes("p24-residual-wave") ? baseLaneP24b : baseLaneP24b + " + p24-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p24 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P25B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P25 rows (scripts/p25/p25-courses.json is
// the committed partition of record — the P24B lesson applied at DESIGN time:
// ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
// P21B/P22B/P24B shape, so the partition was designed upfront and the first
// build runs the direct section with ial-chemistry-17 in the P25B list only):
// ial-chemistry-17 — lifeboat-teachers' Edexcel-IAL core-practical CP1/CP3/CP5/
// CP6/CP7/CP15 numbered register (the machine-checkable WCH CP gate + the
// content-consistency requirement), chemworks' IAL spec-code register, the
// A2-topic lecture registers (chemistry-student, chemistry-with-ir,
// the-chemistry-tutor, lifeboat's A2 faces, toby-dunkin, education-equation,
// allery-chemistry's Edexcel faces, gradefruit, chemistry-in-a-nutshell,
// science-shorts) and the allery-chemistry 41 shipped-id duplicate-coverage
// skips. The child is rebuilt fresh by the inherit section above (the cascade
// reads the EMITTED parents), so the child's own drafts cannot be appended
// before it. Same lane, same drafts, the P11B/.../P22B/P24B shape. These drafts
// carry the llm-draft-external method only (Tier B = 0 of record — the
// paper-question register law).
const P25B = [
  "ial-chemistry-17",
];
for (const course of P25B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p25.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p25.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p25 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P25 rows; drop prior rows by video id
  // and the prior p25 lane entry before re-appending so the replay is a no-op.
  const p25bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p25bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p25-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p25 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p25 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p25b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p25b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p25b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p25b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p25b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p25b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p25b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p25b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p25 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p25b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP25b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP25b.has(k)) errors.push(`${course}: duplicate p25 row across union ${k}`);
    haveKeysP25b.add(k);
  }
  const haveVidsP25b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP25b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p25 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p25 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP25b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP25b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP25b.size,
    specPointsUnmapped: specByCode.size - allSpecsP25b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP25b.size,
    videosUnmapped: content.videos.length - mappedVidsP25b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p25bLane = {
    lane: P25_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p25bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p25 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p25 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p25.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP25b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP25b.includes("p25-residual-wave") ? baseLaneP25b : baseLaneP25b + " + p25-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p25 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P26B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P26 rows (scripts/p26/p26-courses.json is
// the committed partition of record — the P24B/P25B lesson applied at DESIGN
// time: ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
// P21B/P22B/P24B/P25B shape, so the partition was designed upfront and the
// first build runs the direct section with ial-chemistry-17 in the P26B list
// only): ial-chemistry-17 — the demonstration-gate route-table binds (rugby-
// school-chemistry, david-read-chemistry, nigel-baldwin-chemistry,
// flinn-scientific, a-plus-squad, l-tull, preuni-chemistry — the flame-test,
// group-reaction, solubility-trend, decomposition, displacement,
// sulfuric/halide, titration/volumetric routes). The child is rebuilt fresh by
// the inherit section above (the cascade reads the EMITTED parents), so the
// child's own drafts cannot be appended before it. Same lane, same drafts, the
// P11B/.../P22B/P24B/P25B shape. These drafts carry the llm-draft-external
// method only (Tier B = 0 of record — the paper-question register law).
const P26B = [
  "ial-chemistry-17",
];
for (const course of P26B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p26.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p26.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p26 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P26 rows; drop prior rows by video id
  // and the prior p26 lane entry before re-appending so the replay is a no-op.
  const p26bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p26bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p26-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p26 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p26 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p26b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p26b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p26b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p26b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p26b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p26b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p26b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p26b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p26 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p26b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP26b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP26b.has(k)) errors.push(`${course}: duplicate p26 row across union ${k}`);
    haveKeysP26b.add(k);
  }
  const haveVidsP26b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP26b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p26 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p26 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP26b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP26b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP26b.size,
    specPointsUnmapped: specByCode.size - allSpecsP26b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP26b.size,
    videosUnmapped: content.videos.length - mappedVidsP26b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p26bLane = {
    lane: P26_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p26bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p26 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p26 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p26.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP26b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP26b.includes("p26-residual-wave") ? baseLaneP26b : baseLaneP26b + " + p26-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p26 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P27B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P27 rows (scripts/p27/p27-courses.json is
// the committed partition of record — the P24B/P25B/P26B lesson applied at DESIGN
// time: igcse-maths-a-18-foundation IS a P4-inherit child of
// igcse-maths-a-18-higher specMap 110, the P21B/P22B/P24B/P25B/P26B shape, so
// the partition was designed upfront and the first build runs the direct
// section with igcse-maths-a-18-foundation in the P27B list only):
// igcse-maths-a-18-foundation — the FIRST direct sweep of record (the
// foundation number register: the multiplicative-inverse bigram, the
// compound-interest df1, the upper/lower bounds accuracy register, collect-
// like-terms, the open/closed convention, the inequality-region register, the
// four-quadrants/midpoint/gradient faces, modal class, expected frequency) +
// the transformation block. The child is rebuilt fresh by the inherit section
// above (the cascade reads the EMITTED parents), so the child's own drafts
// cannot be appended before it. Same lane, same drafts, the
// P11B/.../P22B/P24B/P25B/P26B shape. These drafts carry the
// llm-draft-external method only (Tier B = 0 of record — the paper-question
// register law).
const P27B = [
  "igcse-maths-a-18-foundation",
];
for (const course of P27B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p27.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p27.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p27 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P27 rows; drop prior rows by video id
  // and the prior p27 lane entry before re-appending so the replay is a no-op.
  const p27bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p27bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p27-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p27 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p27 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p27b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p27b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p27b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p27b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p27b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p27b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p27b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p27b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p27 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p27b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP27b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP27b.has(k)) errors.push(`${course}: duplicate p27 row across union ${k}`);
    haveKeysP27b.add(k);
  }
  const haveVidsP27b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP27b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p27 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p27 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP27b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP27b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP27b.size,
    specPointsUnmapped: specByCode.size - allSpecsP27b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP27b.size,
    videosUnmapped: content.videos.length - mappedVidsP27b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p27bLane = {
    lane: P27_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p27bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p27 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p27 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p27.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP27b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP27b.includes("p27-residual-wave") ? baseLaneP27b : baseLaneP27b + " + p27-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p27 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

// ================================================= P28B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P28 rows (scripts/p28/p28-courses.json is
// the committed partition of record — the P24B/P25B/P26B/P27B lesson applied at
// DESIGN time: ial-chemistry-17 IS a P4-inherit child of
// cie-a-level-chemistry-25, the P21B/P22B/P24B/P25B/P26B/P27B shape, so the
// partition was designed upfront and the first build runs the direct section
// with ial-chemistry-17 in the P28B list only):
// ial-chemistry-17 — the SIBLING-FACE register harvest of record (the named
// entropy/carbonyl unlock: 12.2 disorder, 12.4 natural direction, 12.6 total
// entropy, 15.4 racemic, 15.6 aldehyde/ketone nomenclature, 15.7 properties,
// 15.9 carboxylic nomenclature, 15.10 properties, 15.12 carboxylic-acid
// reactions incl. the ESTERIFICATION clause, 15.13 acyl/ester nomenclature,
// 15.14 acyl-chloride reactions — the Emaan spec-verbatim register, 15.18/15.19
// 13C-NMR) + the ladder binds (8.1/8.14/8.16/8.17/1.12/9.3/10.10/10.21/18.1/
// 19.5 — the Emaan aromatic-amine spec-verbatim register, 5.7). The child is
// rebuilt fresh by the inherit section above (the cascade reads the EMITTED
// parents), so the child's own drafts cannot be appended before it. Same lane,
// same drafts, the P11B/.../P27B shape. These drafts carry the
// llm-draft-external method only (Tier B = 0 of record — the paper-question
// register law).
const P28B = [
  "ial-chemistry-17",
];
for (const course of P28B) {
  const D = join(VIDEOS, "drafts", course);
  const draft = JSON.parse(readFileSync(join(D, "video-map.draft.external-p28.json"), "utf8"));
  const verdicts = JSON.parse(readFileSync(join(D, "owner-review-verdicts.p28.json"), "utf8"));
  if (draft.reviewState !== "owner-reviewed-external")
    throw new Error(`${course}: p28 reviewState is "${draft.reviewState}" — apply review first`);
  const spine = JSON.parse(readFileSync(join(SPINES, `${course}.json`), "utf8"));
  const specByCode = new Map(
    spine.curriculum.nodes.filter((n) => n.family === "SPEC_POINT").map((n) => [n.code, n])
  );
  assertSpineMirror(course, spine);
  const content = JSON.parse(readFileSync(join(MAPDIR, `${course}.json`), "utf8"));

  // idempotency (the P2B law, video-keyed): the inherit section re-derived the
  // child's rows from the PARENT's fresh P28 rows; drop prior rows by video id
  // and the prior p28 lane entry before re-appending so the replay is a no-op.
  const p28bVids = new Set(draft.videos.map((v) => v.id));
  content.mappings = content.mappings.filter((m) => !p28bVids.has(m.video));
  content.review.lanes = (content.review.lanes || []).filter(
    (l) => !String(l.lane || "").includes("p28-residual-wave judgment lane")
  );

  for (const m of draft.mappings) {
    if (m.reviewed !== true || !m.reviewer || !m.reviewedUtc)
      errors.push(`${course}: unreviewed p28 row leaking into content (${m.video})`);
    if (!/^[\w-]{11}$/.test(m.video)) errors.push(`${course}: bad p28 video id ${m.video}`);
    if (m.method === "paper-code") {
      if (!m.anchor || m.anchor.level !== "course" || m.anchor.ref !== course)
        errors.push(`${course}: p28b paper-code row must carry anchor{level:course, ref:course} (${m.video})`);
      if (!m.specs || m.specs.length !== 0)
        errors.push(`${course}: p28b anchor rows carry specs:[] — zero spec weight (§4) (${m.video})`);
      if (m.confidence !== "high")
        errors.push(`${course}: p28b paper-code anchor must be high confidence (${m.video})`);
      if (m.boardMismatch !== false)
        errors.push(`${course}: p28b paper-code anchor is same-qualification — boardMismatch must be false (${m.video})`);
      if (m.kind !== "past-paper-walkthrough")
        errors.push(`${course}: p28b anchor row must carry kind past-paper-walkthrough (${m.video})`);
    } else if (m.method === "llm-draft-external") {
      if (m.boardMismatch !== true)
        errors.push(`${course}: p28b row must carry boardMismatch:true (${m.video})`);
      if (!m.specs || m.specs.length === 0)
        errors.push(`${course}: p28b rows are spec rows — specs must be non-empty (${m.video})`);
      if (m.confidence !== "medium" && m.confidence !== "low")
        errors.push(`${course}: p28b rows are medium/low (${m.video})`);
      for (const code of m.specs || [])
        if (!specByCode.has(code)) errors.push(`${course}: p28 spec ${code} not in spine (${m.video})`);
    } else {
      errors.push(`${course}: p28b rows are paper-code or llm-draft-external — unexpected method (${m.video})`);
    }
  }
  const haveKeysP28b = new Set(content.mappings.map((m) => m.video + "|" + JSON.stringify(m.specs)));
  for (const m of draft.mappings) {
    const k = m.video + "|" + JSON.stringify(m.specs);
    if (haveKeysP28b.has(k)) errors.push(`${course}: duplicate p28 row across union ${k}`);
    haveKeysP28b.add(k);
  }
  const haveVidsP28b = new Set(content.videos.map((v) => v.id));
  for (const v of draft.videos) {
    if (!haveVidsP28b.has(v.id)) content.videos.push(v);
    if (!v.provider || !v.watchUrl) errors.push(`${course}: p28 video ${v.id} missing provider/watchUrl`);
    if (!v.identityMethod) errors.push(`${course}: p28 video ${v.id} missing identityMethod`);
  }
  if (errors.length) break;

  content.mappings = [...content.mappings, ...draft.mappings];
  const allSpecsP28b = new Set(content.mappings.flatMap((m) => m.specs));
  const mappedVidsP28b = new Set(content.mappings.map((m) => m.video));
  content.coverage = {
    specPointsTotal: specByCode.size,
    specPointsMapped: allSpecsP28b.size,
    specPointsUnmapped: specByCode.size - allSpecsP28b.size,
    videosTotal: content.videos.length,
    videosMapped: mappedVidsP28b.size,
    videosUnmapped: content.videos.length - mappedVidsP28b.size,
    mappingRows: content.mappings.length,
    byConfidence: {
      high: content.mappings.filter((m) => m.confidence === "high").length,
      medium: content.mappings.filter((m) => m.confidence === "medium").length,
      low: content.mappings.filter((m) => m.confidence === "low").length,
    },
  };
  const p28bLane = {
    lane: P28_LANE_NAME, task: verdicts.task,
    ruling: verdicts.source, reviewer: verdicts.reviewer, ruledUtc: verdicts.ruledUtc,
    evidenceBasis: verdicts.evidenceBasis,
    rowsApproved: draft.mappings.length, rowsRejected: (verdicts.rejects || []).length,
    rejects: REJECTS_OF(verdicts, verdicts.task),
  };
  content.review.lanes = [
    ...(content.review.lanes || [{
      lane: "external-channels (primary)", task: content.review.task,
      ruling: content.review.ruling, reviewer: content.review.reviewer,
      ruledUtc: content.review.ruledUtc, evidenceBasis: content.review.evidenceBasis,
      rowsApproved: content.review.rowsApproved, rowsRejected: content.review.rowsRejected,
      rejects: content.review.rejects || [],
    }]),
    p28bLane,
  ];
  content.review.rowsApproved = content.mappings.length;
  content.source.p28 = {
    provider: draft.source.provider, method: draft.source.method,
    enumeratedUtc: draft.source.enumeratedUtc,
  };
  content.inputs.p28 = {
    repo: "SyllabAI/syllabai-resources",
    path: `Videos/drafts/${course}/video-map.draft.external-p28.json`,
    task: verdicts.task, reviewAppliedUtc: verdicts.ruledUtc,
  };
  content.generatedUtc = new Date().toISOString();
  writeFileSync(join(MAPDIR, `${course}.json`), JSON.stringify(content, null, 1) + "\n");
  const baseLaneP28b = registry.courses[course]?.lane || "external-channels";
  registry.courses[course] = {
    videos: content.videos.length,
    mapped: content.coverage.videosMapped,
    shelf: registry.courses[course]?.shelf ?? null,
    lane: baseLaneP28b.includes("p28-residual-wave") ? baseLaneP28b : baseLaneP28b + " + p28-residual-wave",
    updatedUtc: new Date().toISOString(),
  };
  registry.generatedUtc = new Date().toISOString();
  console.log(
    `${course}: SHIPPED +p28 specs ${content.coverage.specPointsMapped}/${content.coverage.specPointsTotal} · videos ${content.coverage.videosMapped}/${content.coverage.videosTotal} · rows ${content.coverage.mappingRows} (+${draft.mappings.length} residual-wave rows, post-inherit) · 0 reviewed:false in content`
  );
}

if (errors.length) {
  console.error("GATE FAILURES:\n" + errors.map((e) => "  - " + e).join("\n"));
  process.exit(1);
}
writeFileSync(registryPath, JSON.stringify(registry, null, 1) + "\n");
console.log(`wrote ${registryPath} (${Object.keys(registry.courses).length} courses)`);

// ------------------------------------------------ flags.json videoMap.courses
// Skip-if-current: once P3 landed (PR #906) the lane surface is live; rewriting
// it on every emit would churn flags.json (and fight the file's \uXXXX escaping).
// The status template carries the full lane history (P3+P4+P5+P6+P7) since the
// P6 receipt-sync lane: the P6 emit's skip-if-current had silently left the status
// string at its P4-era text while the P6 commit message claimed P3+P4+P5+P6.
// When the course set is unchanged (P5/P6/P7) the shipped hub flags.json status
// must be hand-synced in the lane PR to match this template.
const flagsPath = join(HUB, "apps/hub/content/flags.json");
const flags = JSON.parse(readFileSync(flagsPath, "utf8"));
const want = [...new Set([
  "igcse-biology-19", ...FRESH, ...P4_FRESH, ...P9, ...P9B, ...P10, ...P11, ...P12, ...P11B, ...P13, ...P13B, ...P14, ...P14B, ...P15, ...P15B, ...P16, ...P17, ...P17B, ...P18, ...P18B, ...P19, ...P19B, ...P20, ...P20B, ...P21, ...P21B, ...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...P27, ...P27B, ...P28, ...P28B, ...Object.keys(inhMap.parents),
])];
const have = new Set(flags.flags.videoMap.courses);
const coursesCurrent = want.every((c) => have.has(c)) && flags.flags.videoMap.courses.length === want.length;
const statusCurrent = typeof flags.flags.videoMap.status === "string"
  && flags.flags.videoMap.status.startsWith("live (T-VIDEOMAP-P3+");
if (coursesCurrent && statusCurrent) {
  console.log(`flags.json already current (videoMap.courses = ${have.size} courses, status live) — left untouched`);
} else {
  for (const c of want) if (!have.has(c)) flags.flags.videoMap.courses.push(c);
  flags.flags.videoMap.courses.sort();
  flags.flags.videoMap.status =
    "live (T-VIDEOMAP-P3+P4+P5+P6+P7+P8+P9+P10+P11+P12+P13+P14+P15): lib/video-map.ts loader + /courses/[course]/videos lane shipped for the "
    + "courses below (igcse-biology-19 site+external; 9 external-channels courses incl. the CIE A-level trio; "
    + "P4 scale pass: 4 shelf-direct Cognito maths lanes, 4 mechanics cross-subject lanes, 35 inherited lanes "
    + "derived from owner-approved parent rows via the committed containment map; "
    + "P5 Cognito completion: 208 owner-reviewed rows onto 5 parents, cascaded to 9 children via the same "
    + "containment map; P6 PhysicsOnline completion: 113 owner-reviewed rows onto the 3 physics parents, "
    + "cascaded to 8 children - ial-physics-19 honestly cascades 0; "
    + "P7 remaining channel pools: 277 owner-reviewed rows onto the 12 science parents, cascaded to 24 children; "
    + "P8 physics-trio honest-empty fill: 8 owner-reviewed rows fill 6 of the trio's 323 empty spec points "
    + "(1,136-video pool remainder re-adjudicated, 610-entry honest reject ledger); "
    + "P9 Mr Hassaan's Maths Channel completion: 3,380 owner-reviewed rows onto 22 maths courses - 2,988 "
    + "course anchors bound by machine-checkable paper codes (zero spec weight, ANCHOR-GRANULARITY sections 4/5/8; "
    + "the channel is paper-code native: IAL WMA/WME/WST + old-register C12/C34, CIE 9709 session codes, CIE 0580 "
    + "extended papers, Edexcel 4MA1/4MB/4PM) + 392 spec rows from the uncoded teaching pool under the tightened "
    + "distinctive-token rule; 13 maths courses leave the honest-empty set (ial pure 1-4, statistics-1, CIE pure "
    + "1-3 and p&s-1/2 at a-level and as; 25-core stays honest-empty - the channel walks extended papers only; "
    + "ial-further-maths-18-further-pure-1 honestly takes 0 rows); GCE/9MA0 and OCR/AQA papers honestly skipped "
    + "per ANCHOR-GRANULARITY section 6; P9 rows on 25-extended and a-18-higher cascade to their inherit children); "
    + "P10 two-pool maths completion: 358 owner-reviewed rows onto 10 maths courses (35 Tier B IAL paper-code anchors + 323 Tier A spec rows; "
    + "statistics-2 and further-pure-1 created fresh, mechanics-2 gains first native rows; legacy 1MA0/GCE/FP2 pools honest no-target); "
    + "P11 multi-cluster uncovered-course lane: 616 owner-reviewed rows onto 33 courses from fourteen channel pools "
    + "(3,116 uploads, 0 overlap with the shipped union): 33 Tier B syllabus/paper-code anchors (9708/41, 0455/0620 session papers, "
    + "WDM11, WMA11-14, 4MA1) + 583 spec rows via the distinctive-token pre-pass, explicit-code class tables, section-marker "
    + "narrowing and per-row re-adjudication; 439/439 oEmbed author==channel-of-record; 22 previously uncovered courses gain "
    + "their first video rows (the CIE IGCSE business/econ/accounting/ICT/CS/EM/geography/English-language pairs, CIE AS+A "
    + "computer science and accounting, CIE A-level economics, Edexcel IGCSE business/geography/ICT, and the last honest-empty "
    + "maths unit ial-maths-20-decision-1 via Mindful Maths' WDM11 chapter course); covered maths/science courses gain increments "
    + "(IAL FP1, pure-1..4 paper anchors, a-18-higher, CIE physics/maths); honest skips 2,466 incl. EconplusDal's UK GCE econ pool "
    + "(760, no Edexcel econ qualification in the spine), GCSE-English register (170), CIE ESL 0510/0511 (54), CIE A-level history "
    + "9489 and O-level US history 0409, predicted/summary compilations; igcse-history-17, cie-igcse-history-18 and "
    + "igcse-economics-17 re-adjudicated course-level to honest unmapped after degenerate single-token binds were caught on review. "
    + "P12 narrow CIE cluster lane: 119 owner-reviewed rows onto the five remaining CIE-native uncovered courses (9609 AS+A "
    + "business x2, 9696 A-level geography, 8291 AS environmental management, 8021 AS general paper) from eleven pools "
    + "(3,642 uploads, 0 overlap with the shipped union): 6 Tier B session/paper-code anchors (9609/42|22|12 O/N/26 predictions, "
    + "8021 GP session papers) + 113 Tier A spec rows via the deduped distinctive-token rule, the four-gate topic-lecture class "
    + "(verbatim / multi-uniq / title-token / title-pair — full-topic lectures bind their topic's spec points as one multi-spec "
    + "row at confidence low, disclosed per row) and N.M section-marker narrowing; oEmbed 119/119 author==channel-of-record; "
    + "honest skips 304 (technique/guidance registers, generic mentions, out-of-lane IGCSE registers); the Edexcel "
    + "English/history/accounting/econ units and RS are declared terminal honest-empty. "
    + "binds re-adjudicated to skips on review. P13 Alt Academy family lane: 650 owner-reviewed rows onto 19 courses "
    + "(650 = 24 Tier B paper-code anchors + 626 Tier A spec rows) from ONE brand's nine channels (the CAIE-native "
    + "multi-subject hub @altacademyorg + 8 subject channels; 985 uploads inventoried, 0 intra-family overlap, 0 overlap "
    + "with the shipped union beyond the 75-video business subject channel that IS the P12 pool): the dominant class is "
    + "the section-name binding (the Alt Academy format names the syllabus section verbatim in a pipe-field — the "
    + "section's TOPIC/SUBTOPIC spec points bind as ONE multi-spec row at confidence low through the verbatim "
    + "field-equality gate, disclosed per row) + distinctive-token binds (df<=3), the four-gate topic-lecture class, N.M "
    + "section-marker narrowing and maths unit-token routing (S2/S1/M1/P1/P2/P3 to the spine's unit courses, shared units "
    + "bound to BOTH the AS and A-level course); CIE paper-number routing per subject for the anchors (sciences papers "
    + "1-3 AS / 4-5 A2; econ/business/accounting by paper level); oEmbed 587/587 author==channel-of-record; honest skips "
    + "310 (guidance/advice/marketing registers, the O-Level register, meta videos, CIE 9990 psychology — no spine "
    + "course — and 2 degenerate generic-token binds re-adjudicated to skips on review); chemistry/econ/accounting/maths "
    + "courses gain their largest single-lane increments (cie-a-level-economics-23 44->134 videos, accounting-21 pair "
    + "roughly triples, maths p&s-1/p&s-2 gain their first real spec coverage); the AS inherit children with direct rows "
    + "(cie-as-chemistry-25, cie-as-physics-25) append post-inherit via P13B. "
    + "P14 channel recon judgment lane: 3,138 owner-reviewed rows onto 34 courses (1,012 Tier B paper-code anchors + 2,126 spec "
    + "rows at 255 medium / 1,871 low) from twelve judgment pools (T1 x10 + T2 x2, 18,005 of the 24,395 uploads inventoried at "
    + "filing, 0 overlap with the shipped union and all prior lane inventories) + the Allery-CIE re-adjudication group (26 "
    + "shipped of 41 candidates reproduced over the P2F pool of record): the P13 gate ladder extended with CIE paper-number "
    + "routing incl. compact ON/MJ/FM session forms and the qp_NN paper-store pattern (ETphysics / Prosperity / CK / Sir "
    + "Faizan 9702; Prosperity 9701/9700), 0580 papers 2/4 extended vs 1/3 core with Zainematics spine-code precedence over "
    + "O-Level branding (405/411 + 188/188 dual-coded titles route; 0606 -> further-maths-additional-25, 9618 -> the CS pair), "
    + "WMA01 C12/C34 IAL-legacy composites -> two units each (124 ExamSolutions anchors), IAL chemistry Unit-N session "
    + "anchors (73 Assil rows onto the 44/319 deficit pool), the Craig'n'Dave CAMBRIDGE 0478 numbered series, Science with "
    + "Hazel's Edexcel-IGCSE register, Mega Lecture no-code AS/A2 class series under the P13 register law and IGCSESUCCESS "
    + "FLE 0500 register rows; ExamSolutions bare GCE session walkthroughs SKIP per ANCHOR-GRANULARITY section 6 (the P9 "
    + "precedent); oEmbed identity 2,900/2,900 unique videos author==channel-of-record (1 thumbnail-liveness fallback "
    + "disclosed per the P2D law); honest skips 21,527 ledgered by class with exactly-once disposition of all 24,486 "
    + "accounts incl. 9 RESERVED lit-21 titles pending the owner decision; the five P4-children with direct rows "
    + "(cie-as-biology-25, cie-as-chemistry-25, cie-as-physics-25, cie-igcse-maths-25-core, ial-chemistry-17) append "
    + "post-inherit via P14B. "
    + "P15 discovery judgment lane: 1,562 owner-reviewed rows onto 32 courses (1,033 Tier B paper-code anchors + 529 spec rows at 529 low / 0 medium) from eighteen discovery pools (T1 x14 + T2 x4; 5,591 uploads found by the gap-targeted search sweep over the corpus residual — 4,711 unmapped spec points, 24 gap clusters, 231 channels harvested, 0 overlap with the shipped union 8,783 incl. P14 AND all prior lane inventories 38,773 AND 0 intra-P15): CIE IGCSE sciences 0610/0620/0625 session/paper registers (chem bio by Hosni — the densest find of the sweep, 0610 x342 + WBI x213 over the two biggest residual gaps — CAIE made easier, Learn Today IGCSE), 0654/0653 shared-paper anchors binding all three sciences of the family (the P13 shared-unit precedent; Science and Stuff), 0417/4IT0 ICT dual register (Nicos Paphitis 0417 x121; Mark Harrison Ed-ICT/CS x93 + 0417 x58), 4MA1 maths-A higher/foundation/modular-24 routing (The Math Pad x197 + Libra Maths x127 — 339 rows onto a-18-higher alone), 0606 additional maths (127 rows onto further-maths-additional-25 via Libra/Gilbert Phoon/Shawn Hew), IAL WPH/WBI/WCH Unit-N session anchors per the P14 Assil law analog (Doctor No Does Science WPH x74 -> ial-physics-19; Hosni WBI -> ial-biology-18), 0452 accounting (Keen Mindz x64 at 100% register), 0455/9708 economics (Learn Economics with Anjuli), 0680/8291 environmental management (Dr. Maria Emam + Everything E.M.), 0460/4GE0 geography (GEO-HACKS), 0500 FLE (Taughtly, both english-language courses), Edexcel IGCSE chemistry/biology (Belal Sir, the AQA-only remainder skipped honestly); oEmbed identity 1,365/1,365 routed videos author==channel-of-record (0 mismatch, 0 dead, 0 thumb fallbacks); honest skips 3,983 ledgered by class with exactly-once disposition of all 5,591 accounts incl. 243 RESERVED lit-0475 titles (Claire Notes) folded into the lit-21 owner decision point; the eleven P4-children with direct rows (the 0654 trio, ial-physics-19, ial-biology-18, ial-chemistry-17, igcse-maths-a-18-foundation, the igcse-maths-a-modular-24 units x4) append post-inherit via P15B. "
    + "P16 lit-21 opening lane: the owner's 2026-11-20 decision \"open lit-21\" overturns the P12 terminal declaration for cie-igcse-english-literature-21 (that course only) and admits the first-ever lit-21 content — the 252 RESERVED lit-0475 titles (P14 IGCSESUCCESS 0475 x9 + P15 Claire's Notes x243) adjudicated onto the freshly opened course: 100 owner-reviewed rows (56 medium / 44 low) binding 101 of 203 spec points through Class W set-text work binds (Songs of Ourselves Vol 1 P4 / Vol 2 P3 / Vol 2 P4 poem guides incl. the full 2025 Part 3 list, the Ted Hughes 15 pair-lines, Othello x23 / A Midsummer Night's Dream x5 / Journey's End x8 / Twelfth Night x2 / A Streetcar Named Desire scene commentary across their per-year drama specs, the Stories of Ourselves Vol 2 story guides); suffix-anchored match rule with the author cross-check, multi-year occurrences disclosed per row (the P13 shared-unit precedent), multi-work tips rows as ONE multi-spec row at low, oEmbed identity 100/100 author==channel-of-record (0 fallbacks); honest skips 152 ledgered by class (scripts/p16/skips.json: no-set-text 106 incl. Macbeth/Kumukanda/the AQA anthologies, character-study 15, out-of-spine board 16, guidance 15); exactly-once disposition of all 252 reserved accounts, 0 collisions. "
    + "P17 gap-profile judgment lane: 2,574 owner-reviewed rows onto 36 courses (1,185 Tier B paper-code anchors + 1,389 spec rows) from the 21 admitted pools of the corrected-code gap sweep (8,927 uploads, 0 overlap vs the shipped union 10,248 incl. P15+P16 AND all prior lane inventories 44,364 AND 0 intra-P17; fresh residual 3,668 unmapped of 10,814): the Pearson-pipe IAL unit-session register ('A level | subject | Unit N | session | Pearson Edexcel' — 171 unit-paper anchors onto the IAL trio, the P14 Assil law extended), 4BS1/9609 business (606 + 129 + 324 + 60 rows across the business courses from Adebayo ABT's on-register library), Ed-IGCSE sciences 4CH1/4BI1/4PH1/4SD0 + modular chemistry 4WCH1/4WCH2, 4MA1/4WM/4MB1 maths, 0606 (4037 dual-branding disclosed) + 0607, 9708 econ (Daniyal Aslam x374), 4GE1 geography-A, 4IT1 ICT, and the lit-21 Class W amendment (possessive Author-Work + hashtag lookahead; mr-quakers 15 rows); honest register calls of record: wilson-chong is the 2012-era UK GCSE modular register (0 binds), nevdoes-econ carries no 9708 codes (3 binds), first-rate/gcse-ready lit families are UK GCSE (0 CIE 0475), mathman's 171 9709 titles SKIP per ANCHOR-GRANULARITY section 6; oEmbed identity 2,474/2,474 routed videos author==channel-of-record (0 mismatch, 0 dead, 3 thumbnail-liveness fallbacks disclosed per the P2D law); honest skips 6,453 ledgered by class with exactly-once disposition of all 8,927 accounts; the fifteen P4-children with direct rows (the IAL trio, the 0607 pair, a-18-foundation, modular maths x4, modular chemistry x2, the science-double-award-17 trio) append post-inherit via P17B. "
    + "P18 gap-profile judgment lane: 1,943 owner-reviewed rows onto 41 courses (1,433 Tier B paper-code anchors + 510 spec rows) from the 21 admitted pools of the fresh post-P17 residual sweep (5,843 uploads, 0 overlap vs the shipped union 12,722 incl. P17 AND all prior lane inventories 53,291 AND 0 intra-P18; fresh residual 3,268 unmapped of 10,814): 4PM0/4PM1 Edexcel IGCSE Further Pure (the new P18 register onto igcse-further-maths-19 — 89 rows, the biggest further-pure find of any sweep), 8021 General Paper (the new P18 register; the indigo pool's family read was tuition marketing — 0 binds, disclosed), CIE A-level sciences 9700/9701/9702 papers 1-3 AS / 4-5 A2 (the P13/P14 paper-number law), 0580 papers 2/4 extended vs 1/3 core with the generalized spine-code precedence over the O-Level duals (4024/2281/5090/7707 — the P14 zainematics law), 4MA1/4WM maths (the sweep's densest 4MA1 find my-grade9-maths-tutor x317 — 504 anchor rows onto a-18-higher/foundation), 0452/0985 accounting (+ the disclosed 7707 dual), 0455 (+ 2281 dual)/9708 econ, 4BS1 business, 0460 geography, 0680 EM '0680/N.M' section-marker lectures, the International-GCSE-ICT register text (ict-at-tda x44 + fiifi's dual 4IT1+0417 lessons), 9609/9708 examcrack predicted papers, and the lit-21 Class W amendment (the disclosed suffix-collision ledger: 'singh song' does not suffix-bind Szirtes' 'Song'; 1 genuine dual-anthology bind — Shelley's 'Ozymandias' on BOTH the AQA Power & Conflict cluster and the CIE 0475 Songs of Ourselves list); honest register calls of record: no-waffle-gcse's '0475 x31' family read was UK GCSE lit (1 bind), the unit-summary pools (chemistry-that-counts WCH, really-academics WCH/WBI) bind only where tokens are distinctive at the df<=3 bar (the P17 team-elevare precedent), examcrack's 9709 maths walkthroughs skip per ANCHOR-GRANULARITY section 6 (the P9/P17 precedent); oEmbed identity 1,566/1,566 routed videos alive (1,562 author==channel-of-record via UC id, 0 mismatch + 4 thumbnail-liveness fallbacks disclosed per the P2D law — oembed 200-null-payload, identity rides on the channel-of-record upload provenance), 0 bad; honest skips 4,277 ledgered by class with exactly-once disposition of all 5,843 accounts; P18 disclosed regex amendments: the P14..P17 guidance pattern's bare 'vision' token (a substring match inside 'revision') word-bounded — the P17 skips ledger carries the same latent effect (disclosed, not re-opened), RE_4IT0 gains the International-GCSE-ICT register text; the thirteen P4-children with direct rows (the IAL trio, the AS trio, igcse-maths-25-core, a-18-foundation, the modular-24 unit-1 pair, the science-double-award-17 trio) append post-inherit via P18B. "
    + "P19 gap-profile judgment lane: 1,091 owner-reviewed rows onto 28 courses (614 Tier B anchor rows + 477 spec rows) from the 25 admitted pools of the fresh post-P18 residual sweep (7,098 uploads, 0 overlap vs the shipped union 14,288 incl. P18 AND all prior lane inventories 59,134 AND 0 intra-P19; fresh residual 2,932 unmapped of 10,814): 0607 International Maths (the NEW P19 register — ginger-mathematician's 52-title family onto the international-maths-23 pair) and 0450 business (+ the disclosed 7115 O-Level dual — the NEW P19 register onto cie-igcse-business-25 from muzammil-ameer-acma/saifullah-ajaz/edubbey), the topic-number register (igbiocomplete's '(topic N.M.K)' 2023-2025 point-number binds — the densest CIE sciences-trio CONTENT find of any sweep, 0610 x272 + 0620 x194 + 0625 x48 — plus the co-ordinated P/B/C-prefixed twin binds where the 2025-2027 co-ord spine carries the same number, the shared-0625-structure law; the combined-23 numbering diverges and is honestly NOT bound), the study-buddy leading/pipe 'N. {Topic}' register with stem token-agreement, the 0654 section-scoped B/P/C register (sciencewithchun's 'Questions by Topic B9...' binds the co-ordinated same-science topic at that index), the chapter-scoped 0417 register (tatchen's chapter-structured series — the chapter index is the bind evidence, the paren concept labels self-verify), the 'IGCSE (9-1) Maths B' infix form (maths-with-mohaiminul 4MB1), the 'O level/ IGCSE Accounting' form (rapid-revision-with-shayan 0452 x127 + 0455 x31), the 'Cambridge AS/A2 Economics' form (the-visible-hand 9708 x59 + 0455 x59), the 'AS/A Level Business' unit-series forms (muzammil/saifullah 9609), 0417 session-paper skills (miss-tech-teacher x73 100% + mr-khan x72 + edubbey x81), and the spaced 'WPH 16' IAL form (the-physics-examiner unit-6 walkthroughs); honest register calls of record: ginger-mathematician's gate '4MA1 x159' family read re-adjudicated to CIE 0580/0607/0606 per the channel's Cambridge branding (the 4MA1 deficits stay open, re-sweepable), benzakademi's '8291 x13' was the Anna-university 'GE8291 EVS' Indian register — 0 binds (the P17 nevdoes/indigo precedent), academic-plus's 'A-Level Business' family was board-agnostic (only explicit 9609/4BS1 titles bind), the-revision-notebook's old-unit topic names fail the 2023-spec token bar honestly (0 binds); oEmbed identity 878/878 routed videos alive (837 author==channel-of-record via UC id, 0 mismatch + 41 thumbnail-liveness fallbacks disclosed per the P2D law — oembed 200-null-payload: miss-tech-teacher x22, education-for-success x16, the-physics-examiner x3 — identity rides on the channel-of-record upload provenance), 0 bad; honest skips 6,220 ledgered by class with exactly-once disposition of all 7,098 accounts; P19 disclosed amendments: the tokenizer stems to singular (consistent on both sides of the df tables), split_fields gains the dash-run separator ('Biology- {topic}' forms), the 0417 code anchors adjudicate before the guidance gate (the P18 fiifi pattern); the nine P4-children with direct rows (the co-ordinated trio, the international-maths-23 pair, ial-physics-19, the science-double-award-17 trio) append post-inherit via P19B. " + "P20 gap-profile judgment lane: 1,870 owner-reviewed rows onto 47 courses (955 Tier B paper-code anchors + 915 spec rows) from the 35 admitted pools of the fresh post-P19 residual sweep (10,611 uploads, 0 overlap vs the shipped union 15,166 incl. P19 AND all prior lane inventories 66,232 AND 0 intra-P20; fresh residual 2,660 unmapped of 10,814): the CIE A-level sciences 9700/9701/9702 paper-number registers (papers 1-3 AS / 4-5 A2, the P13/P14 law) onto the AS/A-level faces (otterbiotutor's 9700 lesson series, ptet's 9701, biochemlogy's 9700 A2 chapter class), the 9706 accounting paper-level law (papers 1-2 AS / 3-4 A2) with the specimen/question-set class onto the accounting pair (study-with-prashna x344 session anchors, adam-viceroy 9706+0452 dual, edex-world paper discussions), the 9709 component routing of record (P1/P2/P3 pure + P4/M1 + P5/S1 + P6/S2 — mathprep/hendrik/walter/maths-camp/refactor-lab; bare component-less walkthroughs still skip per ANCHOR-GRANULARITY section 6, the P9/P17/P18 precedent), 9618/0478 CS (haguin + cswithmrg + the-cs-classroom), the 0653 combined shared-paper law (ptet), the 0460 dual-face law (mr-mathew + e-geo), the WCH/WPH unit-question + spaced-NN classes (miss-natalie WCH, pla WPH, chembase), the modular-science Unit-N-over-code law (pla 4WPH1), 0606 (mathlete/y-mx-c/refactor-lab/sayo incl. the hashtag session class), 0455 (mr-lee), 0680 (mr-mathew), 0450/0264 (salihath), 9708 (ishan), 9609 (salihath/tfp pool-scoped), and the numbered-lesson-series concept law (the tatchen precedent generalized: miss-natalie's Ed-IGCSE series binds after the lesson-code/tag strip with order-based section containment); honest register calls of record: the biochemlogy label-agreement law (channels renumber by playlist index — the marker/label gate + the topic-overclaim re-adjudication gate demote channel-own numbers to token evidence), mathlete's 4MA1 family = the 0580 re-adjudication per the ginger law (the 4MA1 deficits stay open), hendrik's IBDP register and walter's 9231 register have no spine course (0 binds), the-lightup-hub's lit subset rides the Class W predicate (1 honest set-text bind — the AQA/UK-GCSE-branded remainder skipped; the 'unseen 96' is the unmapped set-text structure); oEmbed identity 1,827/1,827 routed videos alive (1,818 author==channel-of-record via UC id, 0 mismatch + 9 thumbnail-liveness fallbacks disclosed per the P2D law — oembed 200-null-payload: refactor-lab x6, mathprep x2, walter x1), 0 bad; honest skips 8,784 ledgered by class with exactly-once disposition of all 10,611 accounts; P20 disclosed amendments: RE_SOLVED gains the hyphenated Paper-N form, paper_num the 9706/9709 raw forms and the qp-dash form, section_marker the dash-run chapter form with the label-agreement gate, RE_0450 the 0264 new-code token, RE_WIT the IAL ICT form, the 9709 component law replaces the blanket IAL-maths pre-gate skip for the seven 9709-carrying pools (IALMATHS_EXEMPT); the eleven P4-children with direct rows (the AS trio, ial-chemistry-17, ial-physics-19, the combined-23 chemistry/physics faces, the co-ordinated physics face, igcse-maths-25-core, igcse-physics-modular-24-unit-1/2, cie-as-biology-25) append post-inherit via P20B. "
    + "Links resolve lessonUrl (site lane, Cognito) then watchUrl (external lanes, YouTube). Rows are "
    + "owner-reviewed (title-only evidence, confidence + boardMismatch disclosed per row; inherited rows carry "
    + "their derivation in inherit); the loader re-filters reviewed:true as defense in depth. One-flip kill "
    + "unchanged: remove the slug (per-course) or the videoMap key (global).";
  writeFileSync(flagsPath, JSON.stringify(flags, null, 1) + "\n");
  console.log(`wrote ${flagsPath} (videoMap.courses now ${flags.flags.videoMap.courses.length} courses)`);
}
