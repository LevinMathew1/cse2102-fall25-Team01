import { describe, it, expect } from 'vitest'

function total(items) {
  return items.reduce((sum, i) => sum + i.qty * i.price, 0)
}

describe('total()', () => {
  it('adds up all items', () => {
    expect(total([{ qty: 2, price: 5 }, { qty: 1, price: 7 }])).toBe(17)
  })
  it('returns 0 for empty array', () => {
    expect(total([])).toBe(0)
  })
})
