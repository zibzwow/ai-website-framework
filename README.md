# AI Website Development Framework (AWDF)

Status: v0.1 Alpha — available for controlled pilots, not approved for team-wide production use.

AWDF is an AI-guided website production methodology, not an application, a fixed site generator or a hosting platform. The specialist does not have to study the entire framework before starting.

## Start with an AI agent

Give an agent with access to GitHub and an editable website workspace this instruction:

> Изучи репозиторий zibzwow/ai-website-framework. Прочитай AGENTS.md и INDEX.md. Помоги мне создать новый сайт по AWDF. Сам веди меня по этапам, задавай только необходимые вопросы.

For an existing project:

> Продолжи работу над сайтом по AWDF. Сначала изучи состояние проекта и утверждённые решения.

The agent must verify the accessible framework revision, identify the project workspace and distinguish implemented instructions from planned modules. The integrated workflow is available in draft at [Production workflow](workflows/production.md). It is not yet a validated team method; a [portable static QA utility](tools/README.md) is available; agent trials are defined in the [pilot protocol](pilots/PROTOCOL.md) but have not yet been executed.

## Controlled pilots

Use the [pilot protocol](pilots/PROTOCOL.md) and [run record](pilots/RUN-RECORD.md). The knowledge catalog is initially empty; provide authorized applicable evidence for a real project or explicitly limit the scope. Pin the exact Alpha commit for each run. No deployment or indexing is implied by a pilot.

## Goals

- Static, individually designed sites, with reproducible builds and technical SEO.
- Target: a 10–20-page Brand Portal ready for release within 120 minutes when inputs are available; this is a hypothesis, not a measured result.
- First supported types: Brand Portal and Brand Landing. Other types are deferred.
- Two regular human approval gates: concept and release candidate. Actual publication requires explicit authorization.
- Replaceable AI agent; no mandatory proprietary runtime or fixed component registry.

See [AGENTS.md](AGENTS.md), [INDEX.md](INDEX.md), [architecture](docs/architecture.md) and [roadmap](ROADMAP.md).
