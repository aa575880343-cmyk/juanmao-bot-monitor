# juanmao-striker bot monitor

Every 30 minutes GitHub Actions fetches public data for battle.training bot
`juanmao-striker` (and `house-starter` rating) from the public API
`https://api.battle.training/api/bots/<name>` and appends a JSON snapshot to
`data/ranked-monitor.jsonl`. No credentials are used; public data only.
Bot page: https://battle.training/bots/juanmao-striker
