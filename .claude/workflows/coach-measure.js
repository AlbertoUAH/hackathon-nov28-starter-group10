export const meta = {
  name: 'coach-measure',
  description: 'Measure a coach variant: launch 3 rounds on public and own buyers, collect the graded runs, score with coach/decide.py',
  phases: ['Setup', 'Launch', 'Collect', 'Score'],
}

// args: { variant: "v11", base: "v7", session: "<authoring_session_id>" }
// The variant must already be committed on its two branches and listed in coach/config.json.
// This workflow only measures. Merging and deploying stay with a human, after reading the verdict.
const HAIKU = { model: 'haiku' }
const ids = { type: 'array', items: { type: 'string' } }

phase('Setup')
const cfg = await agent(
  `Read coach/config.json and coach/README.md in the current repository. For variant "${args.variant}" find its public and own branch names under "variants", then call mcp__happyrobot__get_workflows (load it with ToolSearch first) with workflow_id = use_case_id to find the branch ids of those two branch names. Return the ids exactly as found. Do not change anything.`,
  {
    label: 'read config',
    schema: {
      type: 'object',
      required: ['use_case_id', 'agent_node_id', 'rounds', 'public_branch_id', 'public_branch', 'own_branch_id', 'own_branch', 'public_test_ids', 'own_test_ids'],
      properties: {
        use_case_id: { type: 'string' }, agent_node_id: { type: 'string' }, rounds: { type: 'integer' },
        public_branch_id: { type: 'string' }, public_branch: { type: 'string' },
        own_branch_id: { type: 'string' }, own_branch: { type: 'string' },
        public_test_ids: ids, own_test_ids: ids,
      },
    },
  },
)

const runner = (branchId, tests) =>
  `Follow .claude/agents/coach-runner.md (ignore its frontmatter). branchId: ${branchId}. Run each testId ${cfg.rounds} times. useCaseId: ${cfg.use_case_id}. authoring_session_id: ${args.session}. testIds:\n${tests.join('\n')}`
const collector = (branchId, branch, tests) =>
  `Follow .claude/agents/coach-collector.md (ignore its frontmatter). branchId: ${branchId}. branch_name: ${branch}. runs per test: ${cfg.rounds}. useCaseId: ${cfg.use_case_id}. node_id: ${cfg.agent_node_id}. authoring_session_id: ${args.session}. testIds:\n${tests.join('\n')}`
const halves = list => [list.slice(0, Math.ceil(list.length / 2)), list.slice(Math.ceil(list.length / 2))]

phase('Launch')
await parallel([
  () => agent(runner(cfg.public_branch_id, cfg.public_test_ids), { ...HAIKU, label: `launch ${cfg.public_branch}` }),
  () => agent(runner(cfg.own_branch_id, cfg.own_test_ids), { ...HAIKU, label: `launch ${cfg.own_branch}` }),
])

const collect = (publicTests, ownTests) => parallel([
  ...halves(publicTests).filter(t => t.length).map(t =>
    () => agent(collector(cfg.public_branch_id, cfg.public_branch, t), { ...HAIKU, label: `collect public ${t.length}` })),
  ...halves(ownTests).filter(t => t.length).map(t =>
    () => agent(collector(cfg.own_branch_id, cfg.own_branch, t), { ...HAIKU, label: `collect own ${t.length}` })),
])

const score = () => agent(
  `Run exactly: cd coach && python3 decide.py ${args.base} ${args.variant}
Return its decision, the public and own totals, public_moves, own_moves, and the buyer codes listed in "missing_runs" for public and own. Map buyer codes back to test ids with the "scenarios" table in coach/rules.json. Do not edit any file.`,
  {
    label: 'score',
    schema: {
      type: 'object',
      required: ['decision', 'public_base', 'public_new', 'missing_public_ids', 'missing_own_ids', 'public_moves', 'own_moves'],
      properties: {
        decision: { type: 'string' }, public_base: { type: 'number' }, public_new: { type: 'number' },
        own_base: { type: 'number' }, own_new: { type: 'number' },
        missing_public_ids: ids, missing_own_ids: ids,
        public_moves: ids, own_moves: ids,
      },
    },
  },
)

phase('Collect')
await collect(cfg.public_test_ids, cfg.own_test_ids)

phase('Score')
let verdict = await score()
// Grading lags behind the calls: collect only what is still missing, at most twice.
for (let attempt = 0; attempt < 2 && verdict && verdict.decision === 'incomplete'; attempt++) {
  log(`incomplete: ${verdict.missing_public_ids.length} public and ${verdict.missing_own_ids.length} own tests short, collecting again`)
  await collect(verdict.missing_public_ids, verdict.missing_own_ids)
  verdict = await score()
}
return verdict
