// Supply the editor's dependencies explicitly for the standalone tests.
const { min, max } = Math
module.exports = function makePathfinder({ W, H, pos, walkable, draft, baseAt }) {
  function pathfind([a, b]) {
    const [ax, az] = pos(a),
      [bx, bz] = pos(b)
    if (!walkable(a) || !walkable(b)) return []
    const x0 = max(0, min(ax, bx) - 24),
      z0 = max(0, min(az, bz) - 24)
    const x1 = min(W - 1, max(ax, bx) + 24),
      z1 = min(H - 1, max(az, bz) + 24)
    // Among equally short routes, prefer streets and paving to grass.
    const queue = [a],
      parent = new Map([[a, -1]]),
      cost = new Map([[a, 0]])
    const weight = (x1 - x0 + 1) * (z1 - z0 + 1) + 1
    for (let j = 0; j < queue.length; j++) {
      const i = queue[j]
      if (i === b) {
        const path = []
        for (let t = b; t !== -1; t = parent.get(t)) path.push(t)
        return path.toReversed()
      }
      const [x, z] = pos(i)
      for (const next of [x < x1 ? i + 1 : -1, z > z0 ? i - W : -1, x > x0 ? i - 1 : -1, z < z1 ? i + W : -1]) {
        if (next < 0 || !walkable(next)) continue
        const g = (draft.get(next) ?? baseAt(next)) % 8
        const alt = cost.get(i) + weight + (g === 1 || g === 5 ? 0 : 1)
        if (parent.has(next) && cost.get(next) <= alt) continue
        if (!parent.has(next)) queue.push(next)
        cost.set(next, alt)
        parent.set(next, i)
      }
    }
    return []
  }
  return pathfind
}
