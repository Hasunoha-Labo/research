const test = require('node:test')
const assert = require('node:assert/strict')
const makePathfinder = require('./pathfind.js')

// Synthetic terrain: 0 grass, 1 road, 5 paving. # marks a blocked cell.
function route(rows, draft = new Map()) {
  const cells = rows.join('')
  const W = rows[0].length
  return makePathfinder({
    W, H: rows.length, draft,
    pos: i => [i % W, Math.floor(i / W)],
    walkable: i => cells[i] !== '#',
    baseAt: i => Number(cells[i]),
  })
}

test('a new road changes a tie between two four-step paths', () => {
  const draft = new Map()
  const find = route(['000', '0#0', '151'], draft)
  assert.deepEqual(find([3, 5]), [3, 6, 7, 8, 5])
  draft.set(7, 0)
  for (const i of [0, 1, 2]) draft.set(i, 1)
  assert.deepEqual(find([3, 5]), [3, 0, 1, 2, 5])
})

test('a shorter grass path beats a paved detour', () => {
  assert.deepEqual(route(['555', '000'])([3, 5]), [3, 4, 5])
})

test('a wall cannot be crossed by wrapping between rows', () => {
  assert.deepEqual(route(['0#0', '0#0'])([2, 3]), [])
})

test('no movement is needed at a walkable destination', () => {
  assert.deepEqual(route(['0'])([0, 0]), [0])
})

test('a blocked destination has no path', () => {
  assert.deepEqual(route(['0#'])([0, 1]), [])
})
